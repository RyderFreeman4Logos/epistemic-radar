# @Tristan0x
**Tristan**

Source: https://x.com/tristan0x/status/2114369178568466806?a=IgRNBSpDDSzoXMHIK1w&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @Tristan0x (Tristan)

- ID: `2114311011561812476`
- URL: https://x.com/Tristan0x/status/2114311011561812476

If you've ever wondered why smart TVs are so cheap, this is why.

@log4j rooted his Samsung and found an always-on hot mic, automatic content recognition, geolocation, network mapping, ad targeting and user profiling, shared with Samsung's "400 partners".

A lot of it can be blocked in <15 min, wrote a basic guide below.

What your TV is doing

The main culprit is ACR (automatic content recognition). Your TV screenshots what's on screen, fingerprints it, and sends it home to build your ad profile. Samsung does it every 500ms, LG every 10ms [1].

What is insane: it happens on connected devices too.
Plug in your laptop, your console, your work machine, and your TV can fingerprint that via HDMI [1].
He also found that if your Samsung doesn't have a mic, it'll look for one from a connected soundbar or bluetooth device.
https://x.com/log4j/status/2113762242327892456?s=20
It's on by default, and you likely agreed to it on the setup screen you clicked through in 10 seconds.

Step 1: Turn off ACR

Samsung: Terms & Privacy → Viewing Information Services
LG: Live Plus
Vizio: Viewing Data
Roku: "Use info from TV inputs"
Sony/Google TV: Samba Interactive TV

Menus vary by model, but those are the names to look for. While you're in there, opt out of interest-based ads, reset your advertising ID, decline every optional privacy agreement, turn off voice recognition, and delete apps you never open.

Step 2: Give smart devices their own network

Put the TV, cameras, speakers and vacuum on your router's guest/IoT network. The logic is simple: these devices rarely get patched. If one gets compromised (getting drastically more frequent with AI), it shouldn't be able to see your other devices or home network.

Step 3: Block trackers for the whole house with DNS-level filtering

NextDNS (cloud-based) is easy and has a solid free plan. Pi-hole is a little bit more work if you prefer self hosting. For simplicity we'll focus on the former.

1. Sign up at http://nextdns.io (free tier is plenty)
2. Privacy tab: add a blocklist (OISD is a good bet) and turn on Native Tracking Protection for Samsung, LG, Roku, Amazon (see attached image)
3. Setup tab: copy your endpoint
4. Paste it into your router's DNS settings as DNS-over-HTTPS/TLS (or use the IPs + "Link IP" if your router only does plain DNS)
5. Bonus: block outbound port 53 except to your router. Some devices hardcode their own DNS to get around you

Then open the NextDNS logs and watch how often your TV phones home. It's eye-opening. If an app or update breaks, find the domain in the logs and allowlist it.

Why they do this

TV prices are down 97% since 2000 [2]. Most of that is better manufacturing and brutal competition. But once margins on the hardware hit zero, the cost moved to you.

In Q3 2024, Vizio lost $6.7M selling TVs and made $115.8M in gross profit from ads and viewing data [3]. They've said on earnings calls that they keep TV prices low to grow the audience they sell to advertisers. Walmart bought them in 2024.

This isn't a conspiracy theory either. Vizio paid $2.2M to the FTC in 2017 for tracking 11 million TVs without consent. Last December, Texas sued Samsung, LG, Sony, Hisense and TCL over ACR. Samsung and LG have since agreed to stop collecting that data without explicit consent [4].

TL;DR
1. ACR off
2. Ads + voice off
3. Smart devices on their own network
4. NextDNS filtering on the router

Sources:
[1] ACR study: http://arxiv.org/abs/2409.06203
[2] Cost of US consumer goods: http://aei.org/economics/chart-of-the-day-or-century-8
[3] Vizio Q3 2024: http://sec.gov/Archives/edgar/data/1835591/000183559124000088/exhibit991-q32024.htm
[4] Texas v. Samsung: http://texasattorneygeneral.gov/news/releases/attorney-general-paxton-secures-major-agreement-samsung-ensure-texans-are-protected-smart-tvs

![image](https://pbs.twimg.com/media/HVdLUJYaEAEWQQP.jpg?name=orig)
![image](https://pbs.twimg.com/media/HVdLYcXaEAAmvys.jpg?name=orig)

> **Quoted reply chain (quote depth 1/20): @log4j/2113014142600953868**
>
> #### Q1 @log4j (log4j)
>
> - ID: `2113014142600953868`
> - URL: https://x.com/log4j/status/2113014142600953868
>
> i own a relatively new (2025) samsung tv.
>
> i kept getting weirdly targeted ads.
>
> i tried reversing the firmware but it was aes encrypted and no keys unless tear it apart and do uart/jtag magic.
>
> zero days it is. root shell on new samsung TVs!
>
> discovered PRIVACY HORROR. write up?
>
> ![image](https://pbs.twimg.com/media/HVLvKWgXIAAWNTX.jpg?name=orig)
>
---

### T2 @Tristan0x (Tristan)

- ID: `2114318418233241953`
- URL: https://x.com/Tristan0x/status/2114318418233241953

@log4j Lol so Samsung is running lightweight tensorflow image models to fingerprint almost everything you're watching in real time.

Now you know why you get strangely specific ad targeting after you watch or say things around your devices.

https://x.com/mike64_t/status/2114150399406202896

> **Quoted reply chain (quote depth 1/20): @mike64_t/2114150399406202896**
>
> #### Q1 @mike64_t (mike)
>
> - ID: `2114150399406202896`
> - URL: https://x.com/mike64_t/status/2114150399406202896
>
> Ok, I just checked this, and its literally running a freaking TensorFlow Lite model on 960×540 images with INT8 quantization every couple of seconds in an attempt to figure out what game you are playing.
> It's literally called "alex.tflite" and its literally AlexNet and seems to follow torchvision.models.alexnet. As far as I can tell this does some strange nearest neighbor feature comparisons against a DB and literally doesn't work 99% of the time, you love to see your CPU get wasted every other second by this thing though. It also just seems to dump its results into the void because the consent gate comes later.
> Anyways, here's the tf model graph and some dumped captures.
>
> ![image](https://pbs.twimg.com/media/HVb1282bgAAg6jY.jpg?name=orig)
> ![image](https://pbs.twimg.com/media/HVb4a-6a8AIVTc8.jpg?name=orig)
>
>> **Quoted reply chain (quote depth 2/20): @log4j/2113828949046280384**
>>
>> #### Q1 @log4j (log4j)
>>
>> - ID: `2113828949046280384`
>> - URL: https://x.com/log4j/status/2113828949046280384
>>
>> live-tweeting on samsung findings were fun.
>>
>> i'll let my agents give it a bit more time, but this document is already the most comprehensive breakdown of some key concerns of tizen i've seen run on a live device.
>>
>> it takes like a good while for me just to scroll through it (there's about 44 writeups as of right now on individual functionality).
>>
>> release is probably happening in a few days.
>>
>> ![image](https://pbs.twimg.com/media/HVXTdOeWAAEBM3j.jpg?name=orig)
>>
---

### T3 @Tristan0x (Tristan)

- ID: `2114369178568466806`
- URL: https://x.com/Tristan0x/status/2114369178568466806

@log4j It also appears Samsung might not honour ACR preferences when disabled (unclear whether intentional or not). Best options for the time being:

https://x.com/log4j/status/2114362968422990054

> **Quoted reply chain (quote depth 1/20): @log4j/2114362968422990054**
>
> #### Q1 @log4j (log4j)
>
> - ID: `2114360638893850664`
> - URL: https://x.com/log4j/status/2114360638893850664
>
> ACR off via your preferences menu on samsung TVs should not be assumed to actually disable ACR telemetry.
>
> i’ve found several instances where the checks (whether deliberate or not) are either incorrectly implemented or not checked at all.
>
> full report coming.
>
> for journalists: it’s great you’re reporting on this but i’d ask you to send me a dm requesting access to the full report so you’re not making inferences from my decompilation session that isn’t supported by evidence.
>
>> **Quoted reply chain skipped: already rendered @Tristan0x/2114311011561812476**
>>
> ---
>
> #### Q2 @Tristan0x (Tristan)
>
> - ID: `2114361977535697153`
> - URL: https://x.com/Tristan0x/status/2114361977535697153
>
> @log4j Looking forward to the report, great work btw.
>
> What are your suggestions re ACR preferences not being honoured? The only robust solutions that came to mind were blocking at dns level or disconnecting tv from wifi altogether.
>
> ---
>
> #### Q3 @log4j (log4j)
>
> - ID: `2114362968422990054`
> - URL: https://x.com/log4j/status/2114362968422990054
>
> both are great solutions if you’re just looking to get peace of mind this very second.
>
> an apple tv or rootable & flashable (with open source os’s) android tv box is the way to go, if you don’t mind compromising the aesthetic feng shui of your room.
>
> thanks and appreciate your tweet.
>
