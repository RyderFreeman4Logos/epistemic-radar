# Summary

美国政府称前沿AI实验室私下披露部分加密算法受影响，但未公开细节；NIST沉默，NSA指南含糊，X上恐慌蔓延。专家意见不一，仓促迁移后量子加密成本高风险大；作者主张披露、让NIST领衔、加强资金与技术人才，避免冲动升级。

Source: https://soghoian.net/blog/silence-at-nist-panic-on-x/


---

The U.S. government says AI labs have found weaknesses in some of the encryption we all rely on, but it won't say which ones, and the experts who could explain are staying quiet. This post is background for understanding that situation, which is still developing and only partly public. Here is where things stand as of Friday, December 4.

*Updated December 4 to add NIST's December 3 statement.*

On Wednesday, December 2, NSA put out a press release telling the owners of National Security Systems, which are systems that store classified information, to speed up their move to post-quantum cryptography, meaning algorithms designed to survive a future quantum computer. The same day, NSA, CISA and the White House cyber office issued a [joint statement](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/). Its core message: AI companies privately disclosed "discoveries" affecting some deployed cryptography, and there is no immediate, widespread threat. [Eight tech companies](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography), including Anthropic, OpenAI, Google and Cloudflare, endorsed the guidance the same day.

Meanwhile:

**NIST, which owns the civilian cryptography standards, has said very little.**Its[one statement](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), posted late in the day on December 3, names no algorithms, gives no technical details, and isn't linked from NIST's home page or news pages.**NSA, a generally mistrusted agency that much of the crypto community views as a malicious actor, has been the most useful source of technical information.****Academic cryptographers have largely been silent**about non-public research that the frontier AI labs disclosed to the government or what it means for cybersecurity.**Those who know are, as I understand it, sworn to secrecy.**If they go public, they risk being cut off from information about the most significant event in their field in their professional careers.

That leaves the public, the security community and policymakers to work from analysis and breadcrumbs, which may or may not be accurate.

It helps to separate two things that are getting blended together. On November 30, Anthropic [published research](https://github.com/anthropics/formal-math/tree/main/lattices) on lattice cryptography (the math behind the new post-quantum standards), which outside cryptographers have since [assessed](https://cirg.org/statements/1/) as interesting, but not a threat to cryptography in use. The panic is about something else: findings that haven't been released, which the government says AI companies disclosed privately.

## What NIST said, and what it left out

NIST's [statement](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) is dated December 3 and is short and light on specifics. It says NIST assessed the research Anthropic reported and remains confident in the security of its post-quantum standards. It then tells organizations to aggressively accelerate their planned PQC transition, prioritizing high-risk and critical systems, and says NIST and the cryptography community should re-evaluate how long quantum-vulnerable encryption will remain adequate. It adds that NIST is assessing the adequacy of current quantum-vulnerable standards and will soon release a revised, more aggressive deprecation timeline.

It does not answer the most important questions:

**It names no algorithms.**It refers only to "quantum-vulnerable" standards, so it doesn't say whether RSA, P-256 or anything else is affected, or whether the problem is a quantum one at all.**It doesn't seem to address the private disclosures.**The "confident" sentence is about the research Anthropic reported, which appears to be the published lattice work. It says nothing about the non-public findings the joint statement refers to.

## Without solid information, people are panicking, and panic is an expensive way to do major IT upgrades

Instead, several people have provided tidbits of information, which may or may not be based on non-public information.

**Matthew Prince**, Cloudflare's CEO. In posts on X, he said Cloudflare was briefed and the matter is serious, and advised assuming that RSA and elliptic-curve cryptography, the two workhorses of today's web encryption, are affected.

**Rob Joyce**, formerly of NSA, is urging calm. [In a LinkedIn post](https://www.linkedin.com/posts/rob-joyce-b43445116_people-are-reading-too-much-into-the-government-share-7534248929639444480-xmuw/), he says people are over-reading the advisories, and that this is a strategic priority rather than a tactical emergency.

**Filippo Valsorda**, who maintains the highly regarded Go crypto library, posted his own [analysis](https://words.filippo.io/nsa-advisory/). He infers from which algorithms the NSA guidance flags that the hidden discovery may be a classical (non-quantum) attack on widely used 256-bit elliptic curves.

**Bruce Schneier.** In an edit to his [December 3 post](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html), he says he heard from a reliable source that ECC P-256, a NIST-approved elliptic curve used across much of the internet, was broken, noting that cryptographers define "broken" differently than most people do.

In the absence of solid information about what is and isn't happening, people are panicking. My concern is where the panic leads: a Y2K-style upgrade, except rapid, without Y2K's years of planning and testing.

A rushed migration will be far more costly and disruptive than a planned one, and it can take important systems down while the update is happening. The recent FAA outage is a cautionary example of network changes causing havoc.

## Did NSA know?

Only those with access to classified information can say whether NSA knew about these vulnerabilities ahead of time, and that is the question underneath all of this.

NSA [claims to be](https://www.scientificamerican.com/article/mathematicians-and-computer-scientists-shrug-over-the-nsa-hacking/) the largest U.S. employer of mathematicians. The last U.S. codebreaking successes documented in detail date from World War II. We have no idea what that army of mathematicians and cryptographers has done in the roughly eight decades since.

The Snowden disclosures [revealed a lot](https://blog.cryptographyengineering.com/2019/09/24/looking-back-at-the-snowden-revelations/) about some of NSA's activities: obtaining bulk access to global, unencrypted communications, hacking, and sneaking backdoors into hardware and standards. On codebreaking, they said very little. NSA's codebreaking successes are the agency's crown jewels and are among its most tightly guarded secrets, but presumably the hundreds of experts it employs to break codes have produced something over the decades.

*If* NSA previously discovered these vulnerabilities and kept them secret in order to exploit them, the rushed, expensive and potentially disruptive migration to post-quantum encryption now about to take place could have been avoided. While the migration was already underway, industry thought they had a lot more time. And given the impact on the U.S. and global economy, let alone global security if these vulnerabilities are exploited before they are fully patched, the decision to keep a vulnerability secret should involve people outside the intelligence agencies and the national security apparatus.

## The Vulnerabilities Equities Process was built to weigh secrecy against safety, and the scales are tilted

The government has a process for deciding whether to tell the public about security flaws it finds, and it's tilted toward secrecy. It probably doesn't even apply to attacks against the math of cryptography.

In April 2014, Heartbleed hit: a bug in OpenSSL, then the most popular software encryption library, that let attackers read server memory, including keys and passwords. [Bloomberg reported](https://www.bloomberg.com/news/articles/2014-04-11/nsa-said-to-have-used-heartbleed-bug-exposing-consumers), citing two anonymous sources, that NSA had known about it for at least two years and used it. [NSA denied this](https://www.npr.org/blogs/thetwo-way/2014/04/11/301967026/nsa-denies-it-knew-about-heartbleed-bug-before-it-was-made-public) the same day.

After the accusation, the Obama administration [publicly announced](https://obamawhitehouse.archives.gov/blog/2014/04/28/heartbleed-understanding-when-we-disclose-cyber-vulnerabilities) the Vulnerabilities Equities Process, or VEP: the interagency process for deciding whether to disclose a software vulnerability so it can be fixed, or keep it quiet and exploit it. It actually began in [2010](https://www.eff.org/deeplinks/2015/03/government-says-it-has-policy-disclosing-zero-days-where-are-documents-prove-it), but wasn't announced until 2014. A revised [charter](https://trumpwhitehouse.archives.gov/sites/whitehouse.gov/files/images/External%20-%20Unclassified%20VEP%20Charter%20FINAL.PDF) was published in 2017.

**The deck has been stacked.** The review board's members include NSA, CIA, FBI, Cyber Command and other agencies with intelligence or offensive missions, alongside a few civilian agencies such as State and Commerce. Agencies with multiple component agencies get multiple seats and thus multiple votes, most votes wins, and a majority of the agencies with permanent seats have offensive roles, as [critics](https://www.aclu.org/news/privacy-technology/trumps-new-cybersecurity-rules-are-better-obamas) [have noted](https://www.lawfaremedia.org/article/assessing-vulnerabilities-equities-process-three-years-after-vep-charter).

**Then there's cryptography.** By my reading, the VEP doesn't really address cryptography. The charter routes vulnerabilities in NSA-approved cryptographic functions to NSA, and it doesn't say how flaws in public algorithms and standards would be handled, or whether a cryptanalytic break of a NIST algorithm counts as a "vulnerability" at all.

But even if it did apply, NIST told me several years ago that they stopped participating in the VEP after the first vote in which the decision was made to keep a vulnerability secret. NIST didn't want to be put in the position of knowing about vulnerabilities it couldn't discuss with the people who made the software. This means the agency that approves encryption standards used by civilian agencies and the public wouldn't even be in the room.

## Telling AI labs to stop doing cryptographic research is unwise and it won't work anyway

The Administration has reportedly directed the frontier labs to stop doing cryptographic research. The New York Times reported on December 3, citing unnamed people, that [NSA asked](https://www.nytimes.com/2026/12/03/us/cybersecurity-encryption-ai-nsa.html) OpenAI and Anthropic to pause cryptography research and limit further work to a small team coordinating with the agency. But pressuring U.S. frontier AI companies to stop cryptographic research is not going to make the internet more secure. The math is real, whether it is discovered first by AI labs, or by intelligence agencies and foreign adversaries.

The government obviously can't ban an area of research, but government directives only need to be backed with legal powers if they are challenged. Consider the Administration's prior use of export controls to restrict access to Anthropic's Mythos model. On June 12, a government order [barred access for foreign nationals](https://www.anthropic.com/news/redeploying-fable-5), resulting in Anthropic suspending public access across the board. As [Politico reports](https://www.politico.com/news/2026/06/18/trump-anthropic-ai-export-controls-00966118), the U.S. government doesn't actually have the power to regulate cloud access to AI models. It's unclear if Anthropic didn't understand this at the time, or just didn't want to anger the Administration, but they went along. It's also unclear whether, after the DOGE firings, BIS, the Commerce bureau that issued the directive to Anthropic, understood the limits of its own authorities. It seems likely the AI companies are going to play along here, just as Anthropic did before.

Others won't. If Chinese labs are only a few months behind, they're presumably not going to pump the brakes. Nor, presumably, will NSA, or the intelligence services of any other country with access to advanced, non-neutered AI. And if weaknesses in classical cryptography allow the redemption of long-abandoned bitcoins, private actors will have a huge financial incentive too.

It's also one thing to pressure AI companies not to do any further research into legacy encryption, the stuff everyone is now being told to move away from. It's another to tell the AI labs not to do research into post-quantum encryption, the technology that billions of dollars will be spent rapidly upgrading to because of the recent discoveries. That seems like an awful idea when these algorithms are newer and less battle-tested than RSA and elliptic curves.

## Cryptographers should be briefed and allowed to talk, and NIST, not NSA, should be the voice of the government

**Top cryptographers need to be fully briefed and then allowed to talk to the public, about some of what is happening, if not all.** These are the top scientific experts in the world. They've been trained at great public expense, they teach at some of the best universities in the world, and they are well respected. Let them do their jobs and inform the public, rather than leaving the public to rely on speculation and tweets from CEOs. Independent vetting of a claimed cryptanalytic result is how this field normally works, and right now some of the most widely respected experts are strangely silent and have likely been briefed on the condition of secrecy. That isn't good enough.

**NIST needs to be the lead public voice outlining the facts for the U.S. government, not NSA.** NIST owns the civilian post-quantum standards and many of the legacy standards that people are speculating may be broken. On paper, the audience for NSA's December 2 [guidance](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF) was the companies building software for, and the agencies operating, classified computer systems. NSA sets the cryptographic standards for those systems. But NSA's guidance remains the only detailed technical statement from the U.S. government, so in practice it was the only real statement. NIST's December 3 statement, which went up late that day and isn't linked from its home page or news pages, doesn't change that. It reassures people about the post-quantum standards, promises a faster deprecation timeline, and says nothing about which of the legacy algorithms are at risk, which is the thing everyone is asking.

Meanwhile, the [December 2 joint statement](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) released by NSA, CISA and the National Cyber Director contained no technical details, except for the tidbit that "American [AI] companies have disclosed discoveries that impact the security of some cryptography currently in use."

## Encryption depends on volunteers and underfunded labs

A lot of core internet infrastructure depends on software maintained by [volunteers](https://xkcd.com/2347/) and services run by non-profits.

**Let's Encrypt.** It is now the largest certificate authority in the world by volume, with about [10 million certificates a day](https://letsencrypt.org/2025/12/09/10-years). The NSA's own website and DoD sites use it too. Let's Encrypt announced a [plan for post-quantum certificates](https://letsencrypt.org/2026/06/03/pq-certs.html) in June, and in November that Germany's Sovereign Tech Agency, a government-funded body, is [putting up more than 1 million euros](https://letsencrypt.org/2026/11/05/sta-pq-funding.html) for the work. So: why isn't the U.S. funding this?

**The Open Technology Fund.** The most effective funder in the U.S. government for open source software security is the Open Technology Fund. Its budget is about [$40 million](https://thefai.org/posts/renewing-support-for-the-open-technology-fund). This should be a core national security priority, not just funded as a foreign policy measure to protect journalists and dissidents in authoritarian countries. [OTF previously gave](https://heise.de/-10328335) [Let's Encrypt $800,000](https://heise.de/-10328335).

**NIST.** NIST needs more money. The [recent joint statement by cryptographers](https://cirg.org/statements/1/) makes clear that we need additional cryptographic building blocks based on different kinds of math, so that if one category is found to be weak, there are others to adopt instead. (NIST has already hedged a bit: [HQC](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) is a non-lattice post-quantum backup.) NIST doesn't have the resources to run several competitions for new cryptographic building blocks in parallel. NIST lost more than 700 positions, and [over 70 staff were fired](https://cyberscoop.com/encryption-nist-officials-detail-staff-cuts-impact/) in one March 2025 day as part of DOGE purges. As for the NSF, which funds many academic cryptographers and their PhD students: it [cancelled over 1,000 grants](https://www.aip.org/fyi/funding-cuts-hit-stem-career-pipelines) in April 2025 and halved new graduate fellowships.

**Agility.** Having more building blocks only helps if people can swap them in. The UK's NCSC [made this point](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research) in its own statement: its chief technology officer, Ollie Whitehouse, said cryptographic agility should be an important part of the transition, so that organisations can readily change their cryptography as technologies and threats develop. The cryptographers' joint [statement](https://cirg.org/statements/1/) makes the same recommendation: design agile systems so individual schemes can be replaced quickly.

**The world.** This is a global problem, and governments should be teaming up. NIST's AES was designed by Belgian cryptographers, and the post-quantum standards NIST approved came from teams across Europe, with collaborators in the U.S. and Asia.

Someone needs to run that process. It's NIST right now, but it's an international effort. If NIST doesn't have the resources, other countries should step up, run parallel competitions, and fund cryptographers to develop, submit and vet proposals. South Korea [already did](https://pqshield.com/?p=7048) with its KpqC competition, and the EU has a [coordinated roadmap](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography), though no competition.

## Staffing is policy: the people making cybersecurity policy often lack the background to evaluate it

One of the reasons that the U.S. government was so poorly prepared for this moment is the lack of technical skills among leaders and policymakers in the U.S. government.

**The White House.** Former National Cyber Director, Sean Cairncross, was nominated by the President and confirmed by the Senate in August 2025. He was reportedly dismissed [in November](https://nextgov.com/cybersecurity/2026/11/pentagon-cio-replaces-white-house-cyber-director-sean-cairncross-major-shakeup/417358), with a source close to the White House saying President Trump backed his removal because he lacked cyber credentials. This is not a partisan issue. Anne Neuberger, Biden's deputy national security adviser for cybersecurity, and Harry Coker, Biden's second Senate-confirmed National Cyber Director, both had no technical cybersecurity background. In 2014, Obama's cybersecurity coordinator, Michael Daniel, [defended](https://www.washingtonpost.com/news/the-switch/wp/2014/08/22/does-the-white-houses-cybersecurity-czar-need-to-be-a-coder-he-says-no/) his lack of cybersecurity background, saying that being too deep in the technical weeds could be a distraction.

**NSA.** The NSA director, Joshua Rudd, was nominated by the President and confirmed by the Senate in March after roughly eleven months without a permanent director. My former boss [Senator Wyden opposed](https://www.wyden.senate.gov/news/press-releases/wyden-calls-on-senate-to-reform-mass-surveillance-protect-americans-rights-and-reject-rudd-to-lead-nsa) the nomination, citing Rudd's lack of a signals-intelligence or cyber-operations background.

**DHS and CISA.** The DHS Secretary, Markwayne Mullin, was nominated by the President and confirmed by the Senate in March. Before Congress he ran his [family's plumbing business](https://executivebiz.com/articles/markwayne-mullin-senate-confirmed-dhs-secretary). CISA's acting director for nine months during the Second Trump Administration, Madhu Gottumukkala, [had no prior federal government experience](https://www.politico.com/news/2026/02/28/cisa-cyber-leadership-madhu-gottumukkala-00804515), reportedly failed a counterintelligence polygraph, and one current official called him "unserious" and "asleep at the wheel."

**Congress.** I worked in Senator Wyden's office for a decade until September. For most of my final year, there were three cybersecurity experts working for Senator Wyden, one of whom is an actual [cryptography expert](https://techcongress.io/daniel-reichert). Unfortunately, Senator Wyden's practice of hiring technical experts is not the norm in Congress. In most Congressional offices and committees, there are zero cybersecurity experts or staff with technical backgrounds. This includes the Congressional committees focused on national security issues, which frequently assign the cyber and NSA portfolio to staff without a cybersecurity or technical background.

So when NIST is silent, NSA writes the statement, and few of the officials in charge have a technical background, nobody should be surprised by the chaotic process. Subject-matter expertise has long been a prerequisite for important positions. For more than 70 years, every CDC director had a medical degree, and [the first exception](https://www.techtarget.com/pharmalifesciences/news/366628090/Monarez-becomes-first-CDC-Director-requiring-Senate-approval) was a PhD microbiologist and immunologist. Cybersecurity should meet the same standard, which means putting people who understand technology both in the rooms where these decisions are made, and in positions of authority.

Source: https://soghoian.net/blog/silence-at-nist-panic-on-x/
