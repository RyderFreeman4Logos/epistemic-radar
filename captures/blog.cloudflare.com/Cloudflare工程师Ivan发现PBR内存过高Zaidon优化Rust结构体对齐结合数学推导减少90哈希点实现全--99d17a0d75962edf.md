# Summary

Cloudflare通过优化Pingora后端路由器的pingora-ketama一致性哈希算法，利用数学推导与Rust结构体内存对齐技巧，将每服务器哈希点减少90%并压缩存储格式。团队采用分层灰度迁移策略，独立控制流量比例与数据中心范围，确保平滑切换且可回滚。最终成功在全球范围内回收超过100TB的RAM内存，显著降低了服务资源占用，展示了精细化的系统优化如何带来巨大的基础设施效益。

Source: https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/?utm_campaign=cf_blog&utm_content=20260918&utm_medium=organic_social&utm_source=twitter


---

# Saving another 100TB of RAM with math (and Rust)

![](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYDRYA8R4X8XVQJYTED8Q.01M2PFYEWJNSK872MVT1JSCHA4.png&w=1999&h=1125&f=webp&fit=cover&position=center)

Cloudflare operates at a scale so big that even after working here for years, it doesn’t seem real. We have thousands of servers all over the world with petabytes of RAM and millions of CPU cores, and all of it is pushed to the max. As vast as those resources feel, they are still finite, and when you need every service to run on every node, it doesn’t leave room for wasted space.

At this scale, small improvements are greatly magnified, so even [ 1%-at-a-time](https://blog.cloudflare.com/pingora-saving-compute-1-percent-at-a-time/) improvements are worth celebrating. And some tweaks add up to a lot more: in this post, we’ll look at how small changes to a single algorithm reduced the memory footprint of one of our Pingora-based services significantly. That allowed us to reclaim more than 100TB of RAM globally, on top of the

[.](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/)

__100TB of memory the DNS team was able to shed last month__## Waste not

Maintaining equitable resource sharing between teams is not easy, especially in large organizations. One of the ways Cloudflare ensures the balance is kept is through the tireless efforts of the wonderful Performance team.

This story starts with a ticket filed by __Ivan__* *who found: *Excessive memory usage from *. The finding was that our internal load-balancing service, Pingora Backend Router (yes, PBR), was using significantly more memory than expected — specifically in structures associated with pingora-ketama, which is our open-source library for handling consistent hashing.

__pingora-ketama__in Pingora Backend Router

In order to talk about how we addressed this seeming overuse of memory, we need to talk about what consistent hashing even is, why we are using it in PBR, and how it became so memory hungry. Along the way, we’ll learn some Rust and even a little math.

## Consistent hashing

Consistent hashing is a widely used method for distributing tasks across multiple servers in a way that does not require large changes when servers are added or removed. Internally we use it to route cacheable requests to servers by URL. This allows us to keep only one copy of a file stored per data center and gives a stable way to find the location of each file. We have __mentioned____this____system__[ before](https://blog.cloudflare.com/making-magic-transit-health-checks-faster-and-more-responsive/), but let’s take the time to walk through how and why this algorithm is used and how it works.

The key concept of consistent hashing is that while hash functions can accept any kind of input, their output is limited to a single unsigned integer (32, 64, or 128-bit integers depending on which hash function). This allows us to relate tasks and servers to each other in a *consistent* way. Most discussions of consistent hashing have you think of that output space as a continuous, circular ring that wraps around from its max value to zero. This depiction makes for some nice visualizations, but it can also make the simple concept of integer ranges seem more complicated than it needs to be. For our discussion, we’ll represent the 32-bit output of our hash function as a number line.

![BLOG-3083 2.png](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYJWJTVNF1AD8X3EGCX8Y.01M2PFYMC3AENTX59SWZ8GS892.png&w=711&h=83&f=webp&fit=cover&position=center)

Now, let’s say we have a set of servers, A, B, & C, and a set of tasks t-z. We can map each onto the number line based on the hash of their representative values, so something like IP addresses for servers and cache keys for tasks.

![BLOG-3083 3.png](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYK6HFT6DRJ7MWDY8H82P.01M2PFYMCM9BPF075M24NC1X4R.png&w=711&h=139&f=webp&fit=cover&position=center)

Assigning tasks to servers is now just a matter of finding the first server to the left of each task. We can represent this visually by coloring in the region of hashes that will be associated with each server. Notice that the range covered by server C wraps around to the beginning, hence the idea that hashes exist in a ring.

![BLOG-3083 4.png](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYQ1J3RXHDGGKSZAHMC8W.01M2PFYRT0KZCEHX5EPZ5T9E0W.png&w=711&h=139&f=webp&fit=cover&position=center)

And that’s it. At a base level, consistent hashing is this simple — but it doesn’t take long to see that there is room for improvement. Notice that the range covered by server A in our example is significantly larger than that of either B or C. This is a problem because the fraction of the requests a server handles is going to be proportional to the size of its range on the number line. Ideally we would like to guarantee each server will have an equal size, but because hashes are essentially random numbers, we have to talk about the size of the regions in terms of *statistics*. 😨

## Math and consequences

First: don’t panic. I promise [ I'm not about to lie to you](https://x.com/ThePrimeagen/status/1861040630832742795) and that we will stay safely within the bounds of a day-one probability lesson. When we talk about statistical distributions, there are two big factors that help us quantify uncertainty in helpful ways:

[and](https://en.wikipedia.org/wiki/Expected_value)

__expected value__[. In (over-)simplified terms, expected value gives us a point where measurements based on a distribution will be centered, and standard deviation tells how close to that central point most measurements are likely to be.](https://en.wikipedia.org/wiki/Standard_deviation)

__standard deviation__For consistent hashing, we can calculate these factors for the fractional size of the range associated with one of N servers. (Details on where this formula comes from later).

In terms of concrete numbers, let’s say we have 100 servers. The formulas above give:

That tells us that we can expect that the range each server handles will be centered around 0.99% of the total and most of the lengths to fall within 1% of what's expected. This *sounds* good until we realize that that’s 0.99% of the *total length*. We need to scale the standard deviation by the expected value to see how big the error is as a fraction of the target size. This value is called the [ coefficient of variation](https://en.wikipedia.org/wiki/Coefficient_of_variation).

## What if we add hashes?

The simplicity of consistent hashing is a double-edged sword. It’s easy to understand and implement because everything is turned into easily-relatable hashes on the same numberline, but any improvements to the system will also need to be relatable to that numberline. That means the solution to any consistent hashing problem can only be *more hashes*. It’s less like a [ golden hammer](https://en.wikipedia.org/wiki/Law_of_the_instrument) (a tool with which all problems look like nails) and more like a golden

*nail*in that it turns all tools into hammers.

To solve the problem of imbalanced workloads, we can add multiple hashes to represent each server instead of just one. We’ll get to the math behind this momentarily, but it should make some intuitive sense that while each individual range has a large standard deviation, adding a bunch together should make their total size even out. If we take our three-server example from the above diagrams and add two more hashes at random for each server, we see that it helps even out each server’s workload.

![BLOG-3083 5.png](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYJVCGF4FFQJKGY2X5BYQ.01M2PFYNTC170X6YY4CR09GKE8.png&w=711&h=256&f=webp&fit=cover&position=center)

This is an admittedly contrived example. The random nature of the system means there’s no guarantee how much improvement you will get from adding 2 additional hashes per server, but it should make some intuitive sense that combining more of these hash segments together produces a more even distribution. Each segment in the sum has a chance of balancing another. Maybe one is too short; maybe one is too long. This is essentially what the [ law of large numbers](https://en.wikipedia.org/wiki/Law_of_large_numbers) tells us should happen… The obvious problem is it only works for large numbers. In NGINX, the baseline number of hashes per server is

[, and Pingora uses the](https://github.com/nginx/nginx/blob/0427f5335f7abfbb733a72d6bf3561508f5d8a88/src/http/modules/ngx_http_upstream_hash_module.c#L408)

__hardcoded to 160__[. I’ll spare you the math for now, but if we go back to our 100-server example, if we use 160 points per server instead of just one, the coefficient of variation (which we can think of like an error margin) drops from about 99% to about 8%, a significant improvement.](https://github.com/cloudflare/pingora/blob/200cee483d895dac0bb2698fa6b3bd6347270197/pingora-ketama/src/lib.rs#L136)

__same value as the default__## What if we add more hashes?

We saw above that increasing the number of hashes per server by a constant amount allows us to improve how evenly workloads are distributed per server, but what if we *don’t* want to distribute the work evenly? In Cloudflare’s case, we have some servers that have more storage space than others, so it would be better to have the number of requests allotted to a server be proportional to its disk space. One way to accomplish this is with the ketama algorithm. The naming is a little funny because the algorithm is named after the [ library where it was first implemented](https://github.com/RJ/ketama), and the library was named … well you can

[😶🌫️.](https://www.aboutwayfair.com/tech-innovation/consistent-hashing-with-memcached-or-redis-and-a-patch-to-libketama#:~:text=What's%20up%20with%20the%20name,Heh.)

__google it__For us, since we want workload to be scaled based on storage, we can use the disk space as the weight, which is exactly what the Pingora team has been doing for years. Elsewhere in the company where workloads are more compute-intensive, weights might be based on CPU or GPU count.

## What if we add even *more* hashes???

The last problem we need to address is that so far we are working under the assumption that any server can handle any request, but in practice that is not the case. Things like compliance requirements or enabled caching features mean only a subset of servers can handle any particular request. Unfortunately, unlike before, we can’t solve this problem by adding more hashes to the same ring. We have to add completely* new *rings, and not only that — every *combination* of features potentially needs its own specific ring!

## Storage improvements

One big improvement came from [ Zaidoon](https://blog.cloudflare.com/author/zaidoon/), who had an insight about our

[for storing hashes in PBR. That struct looks like this:](https://github.com/cloudflare/pingora/blob/702f69015e53f7244d6ad2e743de571d859a70a4/pingora-ketama/src/lib.rs#L101-L107)

__struct__```
struct Point {
hash: u32,
index: u32,
}
```


```
struct PointV2 {
hash: u32,
index: u16,
}
```


Unfortunately, Rust doesn’t make it that easy. Changing the size of the index as we did above does nothing to reduce the memory footprint. This is because Rust has alignment rules that require the size of a structure in memory to be a multiple of its largest (or “most aligned”) field. In this case, the hash is the largest with four bytes, so when stored in memory, a Point is required to have size $mN \times 4m$, so the minimum size is eight bytes.

Luckily there are well-known ways around this. You (meaning me) might be tempted to use , but that is controversial for

__#[repr(packed)]__

[. A safer but less readable solution is to store the hash and index as raw byte array and access them with getters. Both methods](https://github.com/rust-lang/rust/issues/27060)

__good reasons__[.](https://godbolt.org/z/1E5TeW1za)

__compile to the same thing__```
struct Point([u8; 6]);
impl Point {
fn hash(&self) -> u32 {
u32::from_ne_bytes(self.0[0..4].try_into().unwrap())
}
fn index(&self) -> u16 {
u16::from_ne_bytes(self.0[4..6].try_into().unwrap())
}
}
```


This simple (if wordy) change reduces the amount of memory used for consistent hashing by a whopping **25%**! In order to do better than that, we’ll need to jump back into the math, so everybody hang on to something; this is the home stretch.

## What if we tried fewer hashes?

You may have noticed that we gave the formula for the standard deviation for the case where there is only one hash per server. Deriving the formula for the case where there are $m k m$ hashes per server is not easy, and most sources only give you an approximation or an asymptotic limit, but not us. I might not be a statistician, but I grew up with a calculus teacher (Hi, Mom!), and I wanted to know the *actual* value. The full derivation is in a [ supplemental post](https://ch.terabyteoff.com), but here is the payoff.

To see how increasing the hash count improves the accuracy, we need to look again at the coefficient of variation.

![BLOG-3083 6.png](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYRGKM5W8VQ7AD0N8R6PN.01M2PFYTVEW2SDA59GSYGZ9CJ0.png&w=715&h=477&f=webp&fit=cover&position=center)

The predictions from my beautiful math only work if we think about hashes in a *continuous* ring, but in practice we use 32-bit numbers for the hashes that have the potential for collisions, and the probability of collisions goes up surprisingly quickly as the number of hashes increases (see the [ birthday paradox](https://en.wikipedia.org/wiki/Birthday_problem)). Collisions matter because in the ideal case, every hash contributes to the volume and distribution of requests handled by the associated server, but a collision means some contributions are randomly dropped, introducing unpredictable error. If we compare some simulated results with 32-bit hashes with the predicted error rate, we can see that for data centers with 2048 servers, the error rate increases: between 10,000 and 100,000 hashes per server.

![BLOG-3083 7.png](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYQ4R6H840503W5XMA131.01M2PFYRREKH97H2TXY9BHXKW1.png&w=715&h=477&f=webp&fit=cover&position=center)

Ultimately, even though this realization feels kind of bad, it’s great news for our plan to reclaim some RAM! Now that we have some math to back it up, we determined that we could decrease the number of hashes we were generating for each server by **90%** without incurring any appreciable error, so that is what we set out to do.

## Migrating without melting origins

There was one more problem: changing the hash ring changes where some cacheable requests go. Even if the new ring is better, switching the whole network at once would effectively invalidate almost all cached content. It would turn a memory optimization into an apocalyptic increase in origin traffic.

So we did not make this a single global flip. For a while, PBR carried both versions of the cacheable load balancer in memory: the old ketama ring and the new smaller one. Each request used our normal migration framework to decide which ring should select the backend. That meant the rollout decision was stable per request hash, and it also gave us a clean rollback path. If anything looked wrong, we could send new requests back through the old ring without redeploying PBR.

We then rolled the migration out in layers. We started with small validation locations, moved through progressively larger groups of data centers, and only then continued toward the rest of the world.

The important part was that we controlled two dimensions independently: how much traffic used the new ring, and where that traffic was allowed to move. A plain global percentage rollout would have spread cache churn everywhere at once. Data-center-scoped rollout kept the blast radius small and made it much easier to tell whether a change was actually safe.

During the migration, we watched backend-selection traces, ring-version counters, PBR connection errors, process memory, startup time, cache behavior, and origin traffic. Once the migration reached 100%, we removed the temporary old-ring path, and voila!

![BLOG-3083 8.png](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYDWJ8YJ655Z0Q7M26HTX.01M2PFYF0XHSPFFTQ6Q7AF6N1B.png&w=715&h=215&f=webp&fit=cover&position=center)

The chart above shows the comparison of the memory used by PBR the week of the change compared with data from a few weeks before, as well as the result of subtracting one from the other. The sharp drop is the day where the version of PBR with the large (now unused) hash rings was decommissioned forever. Looking at the difference, we get the satisfying result that our changes dropped the used memory by 100TB!

![BLOG-3083 9.png](/_image?href=https%3A%2F%2Fblog.cloudflare.com%2F_emdash%2Fapi%2Fmedia%2Ffile%2F01M2PFYDWSYBAXWKE32P19J2NF.01M2PFYGCABGPREMFP3B6MD4NM.png&w=715&h=215&f=webp&fit=cover&position=center)

## Try it yourself

All the changes we talked about in this post are available now in the [ pingora-ketama crate](https://github.com/cloudflare/pingora/blob/main/pingora-ketama/Cargo.toml#L34) in the form of a (for now) unadvertised cargo feature. The

`v2`

ring has the compacted storage format, a faster sorting method, and the ability to scale the base number of hashes per node. Our focus in making these changes had to be on stability and control, so the `v1`

ring is identical to what pingora ketama has always used, and the library makes it possible to run both simultaneously and decide on a request-by-request basis which to use and when. Beyond trying our literal consistent hashing changes, I would like you to take away from this some inspiration to dig into your own systems to see what “simple” or “obvious” decisions are hiding potential wins, if you’re willing to get into the numbers. You might not be able to solve all your problems with *Rust*, but math is universal.