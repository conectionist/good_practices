# Project lessons

Good practices to copy and mistakes to avoid when starting a new project, taken from what really
happened in earlier ones. Written for whoever starts the next project, person or AI agent.

- **Starting a project?** Work through the [day-one checklist](#day-one-checklist), then read the
  topics in [Part 1](#part-1-any-project) as you reach them.
- **Know your stack?** Read only the sections of [Part 2](#part-2-by-language-tool-and-platform)
  that you will use.
- **Working on one of the source projects?** [Part 3](#part-3-what-each-project-still-gets-wrong)
  lists what it still gets wrong.

**How to read an entry.** Under each topic, **Do** is what worked and **Avoid** is what went wrong.
The links at the end are the evidence: `D#62` is issue or pull request 62 of project D, and `D@a16872d` is a
commit. An entry with more than one letter happened in more than one project, so take it most
seriously. **Still happening (D)** means that project D had not fixed it when it was last scanned.
*Precaution* means nothing has gone wrong yet.

## Sources

| Key | Project | What it is | Scanned |
|---|---|---|---|
| D | [romanian_whist_desktop](https://github.com/conectionist/romanian_whist_desktop), "the desktop client" | A card game for Linux, Windows and macOS: C++20, Qt 6, CMake, GitHub Actions. Written mostly by AI agents, September to December 2026. | 24 December 2026, up to v2.8.0 (`251288f`): 66 issues, 135 pull requests, 579 commits, 542 CI runs |
| W | [romanian_whist_web](https://github.com/conectionist/romanian_whist_web), "the web client" | The same game in the browser: TypeScript without a framework, Vite, Playwright, Docker with Caddy, GitHub Actions. Written mostly by AI agents, November and December 2026. | 24 December 2026, up to v2.0.0 (`dabde9e`): 34 issues, 54 pull requests, 291 commits, 188 CI runs |
| S | [romanian_whist_server](https://github.com/conectionist/romanian_whist_server), "the server" | The game server behind the web client: C++20, Drogon, CMake, Docker, GitHub Actions. Written mostly by AI agents, October to December 2026. | 25 December 2026, up to v1.1.1 (`47d8729`): 5 issues, 29 pull requests, 176 commits, 85 CI runs |
| E | [romanian_whist_engine](https://github.com/conectionist/romanian_whist_engine), "the engine" | The oldest of the game's projects: the rules of the game and its computer players, as a library that the desktop client, the server and the terminal client build in. C++20, CMake, Catch2, GitHub Actions. Written mostly by AI agents, August to December 2026. | 25 December 2026, up to v6.0.0 and commit `77d0af5`: 31 issues, 68 pull requests, 239 commits, 267 CI runs |
| T | [romanian_whist_terminal](https://github.com/conectionist/romanian_whist_terminal), "the terminal client" | The same game in a text terminal, on Linux, Windows and macOS: C++20, CMake, Catch2, GitHub Actions. It was one program with the engine until August. Written mostly by AI agents, August to December 2026. | 25 December 2026, up to v2.5.8 (`0910fc1`): 13 issues, 44 pull requests, 104 commits, 167 CI runs |
| A | [romanian_whist_android](https://github.com/conectionist/romanian_whist_android), "the Android client" | The same game for Android phones and tablets. So far a plan and a clickable mock-up, and no app. To be written in Kotlin with Jetpack Compose. Written mostly by AI agents, 28 October to 3 November 2026. | 25 December 2026, `a9ea8a7`: no issues, 6 pull requests, 26 commits, no CI. The repository is private, so its links open only for its owner |
| H | [romanian_whist_site](https://github.com/conectionist/romanian_whist_site), "the website" | The game's website, [ewhist.ro](https://ewhist.ro/): four pages in two languages, served as ready-made files. Astro, TypeScript and plain CSS, Playwright, Docker with Caddy, GitHub Actions. Written mostly by AI agents, 26 November to 9 December 2026. | 25 December 2026, up to v1.0.0 and commit `745948c`: 1 issue, 20 pull requests, 209 commits, 79 CI runs |
| B | [online_shop_business_backend](https://github.com/conectionist/online_shop_business_backend), "the shop backend" | The oldest of all, and nothing to do with the game: the service behind an online shop, with its products, orders and admin login. Python, FastAPI, SQLAlchemy, MySQL, Redis, Docker, GitHub Actions. Written mostly with AI agents, June 2025 to December 2026. | 25 December 2026, version 6.4.0, commit `b2acb37`: 8 issues, 40 pull requests, 471 commits, and the 17 CI runs since October 2026 that GitHub still has |
| F | [online_shop_business_frontend](https://github.com/conectionist/online_shop_business_frontend), "the shop frontend" | The web page of the same online shop, for its customers and its admin. React 19, TypeScript, Vite, a service worker, Vitest, nginx in Docker, GitHub Actions. Written mostly with AI agents, July 2025 to November 2026. | 25 December 2026, version 4.1.0, commit `57b788a`: no issues, 54 pull requests, 513 commits, and the 37 CI runs since August 2026 that GitHub still has |
| M | [online_shop_business_android_admin](https://github.com/conectionist/online_shop_business_android_admin), "the shop's Android app" | An app with which the shop's owner will manage it from a phone. So far a skeleton that greets, several designs, and a new plan with a mock-up. Kotlin, Jetpack Compose, Gradle, GitHub Actions. Written mostly with AI agents, four days in November 2025 and two in December 2026. | 25 December 2026, up to `655ccc3`: no issues, 5 pull requests, 34 commits, 1 release, and 7 CI runs, all of that day. GitHub has no older ones. The repository is private, so its links open only for its owner |

Where an entry names no project, its evidence links do. "The server" and "the Android client" always
mean the game's. Not covered yet: iOS, and a finished Android app. They come with the first project
that uses them. [Adding a project](#adding-a-project) says how.

## Day-one checklist

Most of these were added late in an earlier project and cost more then. Some are still missing
there. The server and the web client started about two months after the desktop client and missed
several of the same ones. The engine, the oldest, got its formatter, linter, sanitizers and time
limits only in December. The terminal client still has none of those four in its CI. The Android
client, still only a plan, puts most of this list in its first phase, but not the time limits. The
website, the newest, had most of it from its first phase. It still lacks required checks, a
formatter and a linter. The shop backend, the oldest of all, still has little of this list: limits,
a health address and agent instructions. The shop frontend has about as little: a strict type check,
its tests in CI and a security policy. The shop's Android app has almost nothing of it, and its new
plan adds a linter, real tests and signing.

**Repository**
- [ ] A licence ([Licensing](#licensing)).
- [ ] The product's name and what each repository holds, settled before the first document.
- [ ] Rules on the main branch that require a pull request and green checks ([CI](#ci)).
- [ ] Secret scanning, push protection and dependency alerts ([Security](#security-and-user-input)).
- [ ] Branches deleted after merging, and large media kept out of git ([Git](#git)).
- [ ] Agent instructions with the comment rules and the limits on CPU use ([AI
      agents](#working-with-ai-agents)).

**Code checks, with the first source file**
- [ ] The latest released versions of libraries and frameworks, with any exception and its reason
      written down ([Dependencies](#dependencies)).
- [ ] A formatter and a linter, each pinned to an exact version, run by CI, and seen to fail once.
- [ ] Compiler or type-checker warnings that fail CI, at the strictest level of all your targets.
- [ ] A check for each written rule that a script can test. Copy the scripts from the last project,
      not only the rules.
- [ ] Memory and thread checkers, if the language needs them.

**CI**
- [ ] A build and test run on every platform you will ship to. For a web app that means each browser
      engine.
- [ ] Every test suite you have. One that only runs by hand protects nobody.
- [ ] Exact versions for runner images and tools.
- [ ] The latest released versions of GitHub Actions, with any exception and its reason written
      down ([GitHub Actions](#github-actions)).
- [ ] A time limit on every job, every download step and every test.
- [ ] A failure when no test ran.
- [ ] Free ports chosen by the system, not fixed ones.
- [ ] A failure when a package that you ship has a known serious fault.

**Release, before the first public download**
- [ ] A test that starts the packaged app on a clean copy of each supported system.
- [ ] The oldest version of each system it must run on, and a check that the built file needs
      nothing newer ([Linux](#linux), [Windows](#windows), [macOS](#macos)).
- [ ] The licence texts inside the package, and the version number shown in the app.
- [ ] A changelog, releases published only when a version tag is pushed, and a check that the tag
      matches the version in the code.
- [ ] A decision on code signing for Windows and macOS.

**Server, before its address is public**
- [ ] A limit on each thing a visitor can hold, set by what it costs ([Clients and
      servers](#clients-and-servers)).
- [ ] An end to every wait on a person.
- [ ] A stop that lets running work finish, tried in CI.
- [ ] A load test on the machine it will run on.
- [ ] A health address, and a monitor on another machine that asks it.
- [ ] SSH with keys only, and a firewall.
- [ ] A login check on every address that changes something, and a test that gets its list of
      addresses from the program.
- [ ] A way back to the previous version, tried once.

**Database, before it holds real data** ([Databases](#databases-and-migrations))
- [ ] A backup that runs by itself, is copied to another machine, and has been restored once as a
      trial.
- [ ] Migrations as the only thing that changes a table, each tried on a copy of real data.
- [ ] The same database version in the tests as on the live machine.
- [ ] The currency and unit of each amount, and the time zone of each time, written into its name.

**Website, before its address is public** ([Websites](#websites))
- [ ] A check in the build that every link, section and picture exists, and that no page is too
      heavy.
- [ ] A security policy that allows nothing inline, from the first page on.
- [ ] A way for new content to reach the live site that nobody has to remember.
- [ ] A title, a description and a sharing picture for each page, and a sitemap given to the search
      engines.
- [ ] One try with JavaScript off, on a real phone, with a screen reader, and in Firefox and Safari.

**Web app, before its first customers** ([Web apps](#web-apps), [React](#react))
- [ ] A limit on the size of what the first page loads, checked in CI.
- [ ] The types of the server's answers made from its own description, not typed by hand.
- [ ] Nothing that needs a login kept by the service worker ([Service
      workers](#service-workers-and-installed-web-apps)).
- [ ] Each place that puts HTML together by hand, tried with a name such as `<b>Ana</b>`.
- [ ] The most important path walked to its last screen on a real iPhone and a real Android phone.

**Library, before another project uses it**
- [ ] One call that sets everything up and refuses a wrong setup
      ([Libraries](#libraries-that-other-projects-use)).
- [ ] One namespace, include guards that start with the library's name, and none of your warnings or
      tests in the user's build ([C++](#c), [CMake](#cmake)).
- [ ] A seed for everything random ([Randomness](#randomness-and-measurements)).
- [ ] The README's example compiled as a test.
- [ ] A changelog that says what to write instead of each removed name.

**Android app, before its first upload** ([Android](#android))
- [ ] The application id, which can never change.
- [ ] A release file that is signed, checked with `apksigner verify` in CI, and installed on a phone from where
      people will get it.
- [ ] Android's own linter in CI, from the first day.
- [ ] Twelve testers for 14 days in a row, if your Google Play account is personal and new.
- [ ] Your registration as a developer with Google, also if you hand the app out yourself.
- [ ] A decision on what the phone's backup may hold, before the app stores a login.
- [ ] C++ code and ready-made libraries built for 16 KB memory pages.
- [ ] A server that also accepts the app's previous version.
- [ ] One try in which Android ends the app in the background.

**Product**
- [ ] Every text goes through translation, tried with a second language in the first weeks, and a
      test that fails on a missing one.
- [ ] User-supplied text shown as plain text by default.
- [ ] Each screen drawn with the most it will ever have to hold ([Interface
      design](#interface-design)).
- [ ] Keyboard use, text sizes and contrast checked on the first screen.
- [ ] The first screen tried on every kind of real device you promise, phones above all.
- [ ] One try with a slow connection and lost requests, if it uses a network.
- [ ] A script that takes the same screenshots every time.

## Four patterns behind most of the trouble

The first four projects show all four, and so do the shop's backend and frontend. The terminal
client and the shop's Android app show the first three. The Android client has no code yet, and
already shows the second and the third. The website shows the first three, the first of them only in
what its reviews caught.

1. **Something did nothing and reported success.** A build embedded no images, a sanitizer run used
   a binary without a sanitizer, a security check passed on a page with no security policy, a deploy
   check accepted an empty commit, three settings of a computer player were never read, eight
   releases lost the Linux or the Mac program without a word, and an older Caddy read a caching rule
   as a header's name. The website's daily job took a failed lookup for "nothing released yet",
   until a review saw it. The shop backend's CI has a step that deletes old images. It asks an
   address that GitHub doesn't have, throws the error away, and has stayed green. The shop
   frontend's CI has the same step. Its linter has been unable to start since its third day, when an
   update wanted the settings in another file. The shop's Android app has a CI job called "lint"
   that runs nothing, and a release for Android phones that no phone can install. Make every step
   fail when it had nothing to work on, and see each check fail once before you trust it.
2. **Green meant less than it seemed.** Tests were green on three systems while the release started
   on none of a user's three machines. More than 2,000 web tests were green while one lost request
   left a card blank. The web client's largest test suites never run in CI at all. The engine's
   tests were green for three months while the computer player meant to be the strongest was the
   weakest. The terminal client's were green for two months while a pause that should wait for the
   player never did. The Android mock-up passed its check for overlaps at five window sizes, and
   nobody had tried the longest round, where the bids cover the other players. More than 700 browser
   tests of the website were green while swipes stopped working on the owner's phone once it had
   been turned. The shop backend's 407 tests are green, and two addresses that change its data ask
   for no login. Four AI models each assessed the shop frontend's security, and none of them found
   its most serious fault. Two wrote that there was nothing of that kind. Each of four designs for
   the shop's Android app has 44 ticked boxes, "Bug fixes" among them, and the app only says
   "Welcome Admin!". Know what each check leaves out, and test the thing you ship where it will run.
3. **A lesson was learned in one place and repeated in the next.** An unlimited parallel build
   killed a CI runner, was fixed and explained in that file, and was written again in a new workflow
   13 days later. One test time limit failed three times in two days, in three files. The web client
   gave its CI jobs a time limit in November, and the server beside it still has none. In the engine
   the owner objected to plan phases in comments, and the next pull request had them again. The
   desktop client's downloads have brought the Windows runtime since October and started on an older
   Linux since November. The terminal client's still do neither. The owner replaced the Android
   mock-up in the web client's tracker, and the Android client's own plan still calls it the target.
   In the website, a review found a check that also accepted the wrong language's page. It was
   corrected in one test file. Two hours later the same check in another file turned CI red, and it
   is still there. The shop backend checks the login at 79 addresses, one by one, and forgot two. It
   gives at most 100 entries unless it is asked for more. The shop frontend found that out with its
   products, then its orders, then its lists, then its published lists, over 11 months. Its white
   text on amber was too weak to read well, and the first designs of the shop's Android app took it
   over. Fix the whole class, and put the rule where the next person or agent will start from, or
   better, in an automatic check.
4. **A debt was written down and kept growing.** Files on the "split this" list gained hundreds of
   lines while they waited, and one flaky test was explained away in eight pull requests. In the
   shop backend a set of API tests was switched off after three weeks, in July 2025, and never came
   back. Its settings are still there as comments. In the shop frontend six tests hang, and five
   pull requests put it down to the agent's own computer. The project's plan for updates had already
   named the likely cause, a version of Node. Writing a problem down doesn't stop it.

## What the projects took from each other

The engine and the terminal client came first, in August, split out of one program. Then came the
desktop client in September, the server in October and the web client in November. The server and
the web client copied the desktop client's agent instructions on their first day. That worked where
a rule was enough, and failed where the desktop client had a script or a setting. In December the
engine copied the scripts and settings themselves. A formatter, a linter and sanitizers were running
in its CI within two days, with the old code cleaned up. The terminal client took its warnings from
the engine and its CI triggers and comment rule from the others, one at a time. It never took what
the desktop client learned about downloads. The Android client is still a plan, from late October.
Its first phase takes over the machine limits, the comment rule, a formatter, a linter and required
checks, and nobody has had to keep them yet. The other way round, the web client built its first
phone layout from the Android mock-up, and got its fault with it. The website came last, at the end
of November. It took its plan, its CI and its security headers from the web client, its reviews from
the server, and its comment rule and picture comparisons from the desktop client. It is the first
that publishes the very image it tested, and the first whose records show a try with a screen
reader. The shop backend is older than all of these, and grew up apart from them. The shop's Android
app was begun in November 2025 and left alone for 13 months after four days. In between, the Android
client's plan took more than a dozen practices from it and turned down five, among them a release at
every push. The app's own new plan, of December 2026, was checked against the shop backend, and
avoids what went wrong with logins in the shop frontend. In October and November 2026 the shop
backend took over reviews by a fresh session, issues rated by severity, and the comment rule. It
took none of the scripts, time limits or repository settings. The shop frontend grew up beside it,
from July 2025. Its rollback script and its step that deletes old images went to the backend within
days, faults included. In October 2025 it repaired the names of the images that CI builds for pull
requests. That didn't go along, and the backend's failed for a like reason in February. It has none
of the scripts or settings of the game's projects either.

| Carried over, and it held | Repeated |
|---|---|
| Few and short comments: 767 lines for 7,563 of code in the server and 2,706 for 18,350 in the web client, against 7,808 for 13,131 | No script for the comment rules, no formatter, no linter (S, W, T, H) |
| A licence from the first commit (S, W, H) | No rule that requires green checks (D, W, S, E, H), and 23 (S), 45 (W) and 54 (E) old branches |
| Merging on green: 47 of 48 in the web client. The server's few early merges had only documents left to check. All 12 of the website's that had a CI run | Pull requests of up to 8,791 (S) and 12,903 (W) added lines |
| Warnings as errors and `-Wshadow` from the first source file (S). The desktop client still lacks the second | Memory checkers that run only by hand (S, T) |
| Every unit and socket test in CI, on two versions of Ubuntu, and the image started and stopped there (S) | No time limits in CI: until a review asked for them (W), until mid-December (E), and to this day (S, T) |
| A test for missing translations, and the version shown in the app, which the desktop client still lacks (W) | Releases within minutes of a large merge (W) |
| Formatter, linter, sanitizer settings and CI triggers, scripts included (E) | The keyboard lost when something is hidden, and a held Enter that decides (W) |
| Warnings as errors from the engine, and one CI run for each push from the desktop client (T) | Downloads that start only on new systems, or without a library they need (T) |
| Time limits in CI, a changelog that CI asks for, secret scanning, tests against the finished image, and a tag that must match the version (H) | Tests in Chromium only, `ubuntu-latest`, and actions pinned to a tag that can move (H) |
| Reviews by a fresh session, and issues rated by severity (B) | No time limits in CI, no formatter or linter, no required checks, and every free safeguard switched off (B, F) |
| Independent reviews, and pull requests with measurements from before and after, since autumn 2026 (F) | A rollback that starts the current code again, and a clean-up step that deletes nothing (F, then B). A repair that only one of the two got (F) |
| A plan checked against the backend's code, with the frontend's lessons about logins in it (M) | A lint step that checks nothing, no time limits, actions pinned to a tag that can move, and until 25 December 2026 a merge that published (M) |

---

# Part 1: Any project

## Planning and process

**Do**
- **Build in small slices, so that each failure has one likely cause.** The desktop client's first
  phase ended in a text log with no graphics, so a wrong card there had to be a data bug and not a
  drawing bug. The engine's large rework was cut so that a set of recorded games had to come out the
  same after every step but one. ([D#7], [D#13], [E#4], [E#8], [E#11])
- **Check a plan against the real code before you build from it.** Reviews of plans found wrong
  claims about the framework, a type that was used but never defined, and a shutdown design whose
  clean path could never run. Two wrong behaviours came from a plan's own wording, and one false
  claim about a library reached a plan, a commit, a comment and a test title. Check it against the
  services it counts on too: the Android client's plan needs two things that GitHub doesn't offer
  its repository ([CI](#ci)). The website's files for the server assumed a Docker network that the
  server doesn't use. One look at the server showed it. The fourth version of the shop backend's
  backup plan found four faults that would have broken the third. One check would have refused every
  backup, and one step would have changed the live database and not the copy. The shop frontend
  tried its plan for updates on a copy first: every update at once, and then all of its tests. The
  plan for the shop's Android app was checked against the backend. Every address in it exists,
  except those that it asks for. It also found that the web page's login works for an app as it is.
  It missed that the backend [takes all phones for one](#logins-and-sessions). It also said that
  nothing sends a notification at a login, and the backend had done that for over a year. This came
  out only when the backend's issues were written. ([D@e948b5f8], [D#12], [D#193], [W#7], [W#8],
  [E@0fa32ff], [E#9], [E#20], [A#3], [H#17], [B#48], [F@0601c02], [M@3ca70a3], [M#5])
- **Before you plan, read your last project of the same kind, and write down what you turn down
  too.** The Android client's plan took more than a dozen practices from an online shop's app, and
  names five that it left out. ([A#4])
- **List open questions with a default answer for each.** Work never blocks on an answer, and the
  pull request says which default it took. The Android client's plan has 32, and the owner has
  answered nine. The plan for the shop's Android app has eight, and none has a default. ([D#26],
  [D#34], [W#3], [S#9], [S#13], [A#2], [H#1], [M@3ca70a3])
- **Write down what each part waits for, and start with the parts that wait for nothing.** The
  Android client's plan lists six things it needs from other projects, and which phase each one
  holds up. Its first five phases need none of them. The one for the shop's Android app has this as
  a table, and says which phases can be built at the same time. ([A#2], [M@3ca70a3])
- **Record decisions: what, why, and what was turned down.** Keep them apart from plans, which go
  out of date. The server also writes under each phase what the owner chose and where the result
  departs from the plan. The website's plan has a table of 25, each with who decided it and when.
  ([D#95],
  [example](https://github.com/conectionist/romanian_whist_desktop/blob/master/docs/DECISIONS.md),
  [W#19], [S#8], [H#1], [H#21])
- **Keep a known-issues file.** Each entry says what the user sees, why it happens, why it was left
  and where it is scheduled. Without the third, the next reader thinks it was missed. The engine
  writes them into the design document of the part they concern.
  ([example](https://github.com/conectionist/romanian_whist_desktop/blob/master/docs/KNOWN_ISSUES.md),
  [E#18])
- **Move open work out of a finished plan before you archive it.** Ten unticked boxes became nine
  issues, one of them a possible hang that is still open. ([D#95], [D#96], [E#53])
- **Rate each issue for severity, complexity, regression risk and value.** It lets the owner choose
  quickly, and it puts cheap safeguards first. ([D#50], [D#152], [E#42], [B#41], [B#42], [B#43])
- **Put related issues in order under one parent, and settle there what they share.** Fourteen
  issues got an order with a reason for each place, and one answer to "what does this become on a
  phone?". Two features waited for the new layouts, so each was fitted once. ([W#40], [W#49],
  [E#42], [E#81], [T#25])
- **Do first the change that all the others need, with nothing visible in it.** One import of shared
  texts came before the features that used them, and kept 30 old texts alive until each feature
  removed its own. ([W#48], [W#51], [E#19], [E#82])
- **Split a "nothing works" report into one issue per cause, each with its own "done when".**
  ([D#52] became [D#57], [D#58] and [D#59])
- **Treat an issue's cause and fix as a guess to check.** One issue blamed the framework and
  proposed shipping an extra library; the cause was the app's own link line. Say in the pull request
  where the issue was wrong. Search before you delete, too: two issues listed a text as unused that
  was still in use. Two of the engine's issues described a real fault and a fix that made play
  worse, and were closed without a change. ([D#58], [D#65], [D#167], [W#48], [W#55], [E#66], [E#86],
  [T#25])
- **Say what you did not build, run or test.** The shop frontend's newest pull requests also end
  with a list called "Not in this PR". ([D#55], [D#112], [W#73], [W#79], [S#23], [S#27], [E#74],
  [E#77], [T#47], [T#51], [H#7], [H#21], [B#40], [B#48], [F#48], [F#49], [F#54])
- **Write the expected time beside each step, and the real time when it is done.** In four of seven
  steps in the engine, writing the code took less than half of the expected time. A full measurement
  took almost all of it each time, so that is what set the pace. ([E#92])

**Avoid**
- **Huge pull requests.** The desktop client had three in ten days, of 3,467, 8,578 and 10,672
  changed lines. The 8,578-line one cut off part of the screen for one player, and that shipped in
  three releases. The web client did the same: 12,903 added lines in one, and nine of its last 17
  added 1,900 to 5,900. One made a table up to a third smaller and was repaired six hours later. The
  server had one of 8,791 added lines, merged 69 minutes after it was opened. Since its 1.0.0 the
  largest has 1,499. The engine merged 4,475 lines five minutes after they were opened, and [paid
  for it later](#code-review). The terminal client's first had 2,609 added lines and was merged 11
  minutes after it was opened. Both faults that its players saw for months came with it. The shop
  backend replaced its whole login in one of 5,602 added lines. The shop frontend had three of 3,925
  to 7,173 added lines, the largest of them only tests. **Still happening (D, W).** ([D#176],
  [D#185], [D#187], [D#197], [W#7], [W#71], [W#73], [W#84], [S#5], [S#27], [E#14], [T#1], [B#29],
  [F#39], [F#42], [F#44])
- **Writing a debt down and then adding to it.** In the desktop client a dialog file went from 1,048
  to 1,576 lines with its "split this" issue open, a class cut to 575 lines is back at 826, and a
  piece of code copied five times now has a sixth copy. In the web client one file went from 403 to
  1,159 lines in eleven days with no issue at all. Pay the debt when you next touch the code, or set
  a size limit in CI. **Still happening (D, W).** ([D#164], [D#165], [D#115], [D#176])
- **Leaving a limitation in a pull request's text only.** Nobody finds it after the merge. Put it in
  the known issues or the tracker. Seven pull requests of the web client list 38 known limits, and
  few became issues. The website gathers everything left open in one list at the end of its plan,
  and the commit that closes a phase brings it up to date. Making the list turned up one task that
  belonged to nobody. **Still happening (D, W).** ([D#176], [D#197], [W#69], [W#79], [H#8])
- **Filing an issue without searching first.** Three of the desktop client's 66 issues were
  duplicates, all filed from review findings. ([D#113], [D#158], [D#160])
- **Settling a name late.** The first plan called the web client "the page", a word that also meant
  three other things there. Ten days after a rule against it, almost 600 lines still had the word,
  though not all in that sense, and renaming the deployment would now lose its certificates. The
  server has the word in almost 200 more. The server's repository got a new name after six days. The
  same day part of its plan moved to another repository, and the rest got a new file name. Reviews
  of the texts that followed found 35 problems in three projects. **Still happening (W, S).**
  ([W#52], [W#53], [S#31], [S#32], [S#3], [S#4], [W#1], [A#5], [A#6])
- **Names that promise something nobody has measured.** Four strengths of a computer player were
  called Easy, Medium, Hard and Brutal, and Brutal often finished last. New names meant a breaking
  release, two days after the release before it. ([E#35], [E#81], [T#16])
- **Recording a decision where the project it is about won't see it.** In December the owner
  decided, in the web client's tracker, that the Android mock-up "is no longer a reference". Nothing
  in the Android client's repository says so, and its plan still calls the mock-up the target. Write
  such a decision into every project it touches. **Still happening (A).** ([W#40], [W#49], [A#2])
- **Asking another project for something only in your own plan.** The Android client needs the
  server to send notifications, and to accept the app's previous version. Its plan has said so since
  October, and neither the server's plan nor its issues mention it. File an issue there. The shop's
  Android app needs three things from the backend, and for 18 days they stood only in its plan. Now
  each has an issue. Writing them showed that one of the three was already half done. **Still
  happening (A).** ([A#2], [A#3], [M@3ca70a3], [M#5], [B#49], [B#50], [B#51])
- **Building for a stop-gap address.** The website was to start on GitHub Pages and move to its own
  server later. A second build, a test server that answered as Pages does, and a deploy workflow
  were written, tested and reviewed. After twelve days the owner bought the domain, and all of it
  was removed without ever being used. Settle where it will run before you build for it. ([H#1],
  [H#3], [H#13], [H#16])
- **Planning things that nobody starts.** The shop backend has 31,338 lines of documents beside
  19,647 lines of code. One is a specification of 7,016 lines for a template of a better server,
  written in January, with nothing built. Its four plans for backups add up to 6,101 lines, and a
  backup is still a script that somebody starts by hand. Build the small version first. The shop
  frontend has 40,982 lines of documents beside 28,778 of code. A plan to move to one repository
  with several parts was written in October 2025 and again a year later, and nothing has been built.
  Its plan for updates is from October 2026, was tried and found good, and none of it has been
  applied. The shop's Android app has 14,447 lines of designs beside 146 lines of Kotlin that show a
  greeting. **Still happening (B, F, M).** ([B@4db69b7], [B@07b8997], [B#48], [F@2f10a62], [F#51],
  [F@0601c02], [F@8f6c144], [M@e8790fc], [M@d3033b2])

## Git

**Do**
- **Do a large rework as reviewed pull requests into an integration branch.** In the desktop client
  seventeen of them reached the main branch in one merge commit, and the main branch stayed
  releasable. The price: users saw nothing new for 25 days. The server built its first nine phases
  in the same way. The website reached its main branch, and the public, in one merge on its
  thirteenth day. ([D#42], [S#20], [H#18])
- **Give a mass reformat its own commit, and list it in `.git-blame-ignore-revs`.** Merge that pull request without
  squashing, because the list names the commit by its hash. ([D#116], [E#70])
- **Do sweeping changes when no other branch is open.** ([D#50], [D#54], [E#56])
- **Bring over the idea of an old branch, not the branch.** Merging one that was four phases behind
  would have deleted about 13,000 lines. ([D#10], [D#18])
- **Settle which repository holds what before you write the documents.** One was renamed and split
  in two on the day its first phase was merged. Two reviews then found 35 problems, mostly wrong
  names, links and section numbers. The engine's repository first held the plans of both clients,
  and moving one left seven broken links. ([W#1], [W#2], [S#3], [S#4], [E#40], [E@1270b8a])

**Avoid**
- **Films, GIFs and other large media in the history.** The desktop client's `.git` folder is 101 MB,
  and each remake of three README GIFs adds about 7 MB for good. Use release assets or a separate
  place. The website's repository is 41 MB after two weeks. It has short videos in place of the
  GIFs, but keeps each screenshot as a PNG of up to 1.4 MB. **Still happening (D, H).**
  ([D@f33344d], [D#182], [H#7], [H#16])
- **Keeping files you want in the build folder.** It is ignored by git and gets deleted. ([D#66])
- **Letting merged branches pile up.** The engine has 54, the desktop client 50, the web client 45,
  the server 23 and the terminal client 15. One repository setting deletes them on merge. The
  website's repository holds only its main branch. The shop backend has nine. The shop frontend has
  21 besides its main one. At least one of them holds a finished repair that [was never
  merged](#phones-and-touch-screens). **Still happening (D, W, S, E, T, B, F).**
- **Squash messages that paste every step.** They keep statements that a later step undid. Rewrite
  the message to describe the result, as the web client now does. **Still happening (D).** ([D#146],
  [D#185], [W#57], [W#79])
- **Squashing a branch that something else is built on.** The next branch then conflicted in every
  file that both had added. A commit that another repository pins as a submodule drops out of the
  history in the same way. In the engine a pull request had to be opened again because of it.
  ([W#27], [W#1], [E#6], [E#7])

## Code review

**Do**
- **Have someone who did not write the change review it, small ones too.** Eight pull requests in a
  row were finished with green tests, and their reviews then found 7 to 15 problems in each. It was
  the same in the web client. In the server, the session that wrote a change found 8 problems in it,
  and a fresh reviewer then found 5 more. In the engine, reviews of six small changes found 4 to 14
  problems each. The session that drew the Android mock-up marked its own work, with better marks
  than before on seven points of eight. Three reviews after that led to 39 listed fixes. In the
  website, 14 reviews found 153 problems. In the shop backend nobody had the whole code reviewed
  until October 2026. That review found that an order was stored at whatever price the visitor's
  browser sent, which had been so for 14 months. In the shop frontend independent reviews began in
  November 2026. The first found that two pull requests about speed and accessibility had each
  broken something: on a slow connection the page said "your cart is empty" right after an order,
  and a sign that the law asks for had been made smaller. ([D#35] to [D#42], [W#3], [W#45], [W#54],
  [S#27], [E#92], [E#98], [E#99], [A@fa6f30e], [A#1], [H#1], [H#16], [B#35], [B#40], [B#45], [F#52],
  [F#53], [F#54])
- **Review the fixes as hard as the feature.** One pull request fixed 11 findings, and its own
  review found 11 more, at least eight of them caused by the fixes. In the web client, eight second
  reviews of the fixes alone found 6 to 21 more problems each. In the server they found 5 to 13, one
  of them a data race that a fix had added. In the engine, a fix for cards dealt twice freed memory
  that was still in use, and only the next review saw it. In the terminal client a library could
  still slip past its pinned version, and it took three reviews to close every way round. Even in
  three pull requests that changed only names and links, the review found 14 problems, and the
  review of its fixes 21. In the website a second review found 4 to 24 more problems, six times out
  of six. ([D#32], [W#1], [W#5], [W#7], [W#8], [W#26], [W#45], [S#2], [S#7], [S#13], [S#18], [E#5],
  [E#8], [T#27], [A#5], [H#1], [H#3], [H#12], [H#16])
- **When you fix a finding, test the opposite mistake too.** Fixes overshoot. A countdown was read
  aloud every second, and after the fix nobody was told the time limit. A setup in the wrong
  language was shown, and after the fix one game in the other language erased it. It happened four
  times in two weeks. In the terminal client a pause needed two presses of Enter. After the fix it
  didn't wait at all in a game you play, and ten releases went out like that. On the website two
  fingers could not enlarge a screenshot. After the fix, a drag over the enlarged picture changed it
  for another. The next fix switched swipes off at a zoom too small to see, and the owner's phone
  showed that a week later. ([W#8], [W#13], [W#26], [E@899ffc9], [T@52f227e], [T#19], [H#7], [H#19])
- **Check each finding before you act on it.** Some are wrong: one had the behaviour backwards, and
  a review of the whole code got several facts wrong. Of 22 findings in two reviews, five were only
  partly right. ([D@8bdad451], [D#152], [W#3], [W#5], [E#98])
- **Have each finding rated, and let the owner choose.** One to five for its severity, and one to
  five for the work to fix it. The author checks each finding and says what to fix and what to skip.
  Nothing is changed before the owner decides. ([S@8d6d942], [S#9], [S#13], [E#92], [H#1], [H#5])
- **Fix one finding per commit, with a test that fails on the old code.** ([D#35], [D#40], [E#5],
  [E#8], [H#9])
- **Review the whole release once more, even if every part was reviewed.** That review found a right
  click that played a card and a stated minimum version that did not work. The web client skipped
  it, and its 1.0.0 had a keyboard fault that its own tests had already shown. ([D#42], [W#16],
  [W#23])
- **After a big push, ask for a blind review of the whole code.** Give the reviewer no history and
  no earlier review, then turn the confirmed findings into rated issues. The rating went from 6 to 8
  out of 10 in about five weeks. The engine's code got 7, and the eight issues on its list were done
  within two days. Such a review judges how the code is written, not whether it does the right
  thing: it named none of the faults that the engine's strongest player had at the time. The
  terminal client's code got 6, and four weeks later its list was done in one evening, except for
  two items that were moved. That review did find a real fault: a hint that named the wrong rule.
  ([D#49], [D#50], [D#151], [E#41], [E#42], [T#24], [T#25])
- **When you move code, log the old bugs you find and fix them separately.** The move then stays
  easy to check. In the engine, reviews of three pure clean-ups reported four old faults, and one of
  them had made the computer player meant to be the strongest the weakest. In the terminal client,
  reviews of nine small pull requests turned up six older problems, and each became an issue.
  ([D#112], [D#129], [D#130], [E#62], [E#66], [E#71], [E#72], [T#25])

**Avoid**
- **Losing the review's findings.** Apart from two pull requests in the engine's first days and one
  comment in the website's, no project has a review on GitHub. What was rejected, and why, is mostly
  gone from the desktop client and the web client. The cure is a table in the pull request: finding,
  severity, verdict, and the fix or the reason to skip it. The web client did that at first, and has
  stopped. The server keeps it for each phase, in the pull request or in its plan. The engine now
  ends a pull request with what its review found, what was fixed, and what was left and why. The
  website writes them into the pull request and into its plan, with the owner's decision. **Still
  happening (D, W).** ([W#3], [W#5], [W#26], [S#9], [S#13], [S#18], [E#98], [E#99], [H#5], [H#16])
- **Merging the most difficult code without a review.** The engine's cleverest computer player,
  4,475 lines, was merged five minutes after it was opened, with a few lines of description. Three
  months later, reviews of other changes found nine faults in it, and fixing one of them was worth
  42 points a game. Three of its settings were never read at all. ([E#14], [E#36], [E#81], [E#83])
- **Merging your own work without a pause.** In the shop frontend 19 of 54 pull requests were merged
  within five minutes of being opened, and only 46 of the 415 steps on its main branch came through
  one. It has three review comments in all, by the owner, on a single pull request. They led to
  about 30 comments and ten log lines being taken out. The first two pull requests of the shop's
  Android app had no description. One was merged 21 seconds after it was opened. ([F#39],
  [F@376fe50], [M#1], [M#2])

## CI

**Do**
- **Build and test on every platform you ship to, from the first week.** With Windows unchecked for
  a few days, code landed that did not compile there, and nobody knew until it was switched back on.
  Five times a change turned the engine's CI red, and each time the fault showed only on Windows or
  macOS. In the terminal client that was true of three pushes out of five. ([D#11], [D#18], [E#19],
  [E#20], [E#23], [E#32], [E#82], [T#1], [T#27], [T#33])
- **Pin runner images and tools to exact versions.** Two floating versions broke two systems in one
  afternoon. Later a floating image moved to a newer system and broke first a build, then a release.
  In the server, `ubuntu-latest` had quietly become the newest Ubuntu. Two jobs then tested the same compiler,
  and the one the owner uses went untested. In the terminal client the same move made four releases
  that start only on Ubuntu 26.04. Nothing in the project mentions it. A new test that needed the
  older image then pinned it by chance. ([D#2], [D#44], [D#62], [S#13], [T#21], [T#34])
- **Set a time limit on every job, every download step and every test.** The real defaults were 6
  hours for a job and 10,000,000 seconds for a test, not the 25 minutes the project assumed. The
  server has none, on jobs or on tests, so a hang would run for six hours. The engine had none until
  mid-December. The terminal client has one, on a single test. The website had them from its first
  workflow. The shop backend has none. The shop frontend has none either. Nor has the shop's Android
  app. **Still happening (S, T, B, F, M).** ([D#153], [D#167], [D#172], [W#5], [S#33], [E#59],
  [E#78], [T#34], [H#3], [M#2])
- **Take limits from measured runs.** Five minutes sounded generous for a step whose slowest healthy
  run took 299 seconds. A size budget of 70 MB was planned for an image whose base alone is 66 MB.
  The server's limit on games was guessed at 50 and measured at 40. The website's job had 20
  minutes. One day a slow package server took 15 of them, and the run was cancelled with every test
  green. ([D#172], [W#5], [S#18], [H#21])
- **Make a check fail when it checked nothing.** A wrong path, a missing folder and an empty test
  run all passed at some point. So did a deploy check that asked whether the page "contains" the
  right commit: an empty commit is contained in everything. The engine's first test run on Windows
  would have found no tests and passed. A review saw it in time. The shop frontend's CI prints how
  many known faults its packages have, and stays green at 40. In the shop's Android app the job
  called "lint" only prepares the machine, because its commands are commented out. It can't turn red
  over the code, and the build waits for it. **Still happening (M).** ([D@d3303a7], [D#89], [W#13],
  [E#5], [E#74], [T#9], [M@b56da71])
- **In a job that runs by itself, treat "I couldn't look" as a failure.** The website's daily job
  took a failed lookup of the newest version for "no version yet", and an image that it couldn't
  fetch for "not published yet". Both would have ended green every day. A review found it before the
  first run. ([H#16], [H@93ed51d])
- **Prove each new check with a commit that must fail.** Push it, see red, remove it. Where you can,
  prove it on every run: the website's CI makes two builds that have to fail, and looks for the
  right message. ([D#83], [D#84], [E#58], [E#79], [T#33], [T#34], [H#12], [H#16])
- **Write the check together with the fix.** A packaging fix silently did nothing, and the check
  added beside it caught that. ([D#60])
- **Read why a run is red before you react.** Of 127 failed runs in the desktop client, 96 were
  billing, quota, runners or downloads. In the web client none of nine was a fault in the app. That
  kind of reason is often in the run's annotations, not in its log. In the server the one test
  failure in 85 runs was a race in a new test. In the engine eight of 17 were a missing macOS
  machine. In the terminal client 13 of 25 were a payment problem and six a missing macOS machine.
  In the website 12 of 79 were red. Four were updates pointed at a branch that was still empty, and
  five were its daily job, right to complain. ([W#74], [W#84], [S#23], [E@77d0af5], [T@46394ef],
  [T#40], [H#2])
- **Put style rules in a script that runs the same on your machine and in CI.** The format, lint and
  comment checks have not failed one CI run since they were added. ([D#89], [D#116], [D#119],
  [E#70], [E#74])
- **Rehearse on the pull request what only runs on the main branch.** Here, every pull request that
  bumps the version prints the release notes it will publish. The terminal client put off proof of
  origin for its downloads, because its release step can't be tried before a merge. The website
  listed in its plan what can only be tried after the merge, under the phase that would try it.
  ([D#170], [T#27], [H#6])
- **Write beside each check whether it blocks a release, and why.** ([D#84], [D#119])
- **Run what your README tells people to do, in the README's own words.** A documented way to start
  the server could never work, and CI had never run it. The first fix then tested a setting nobody
  was told to use. Now CI cuts the example out of the README and runs that. The engine compiles its
  README's example as a test, after every sample there had come to call functions that were gone.
  But CI skipped changes to the README until December, so a broken example could still be merged.
  The website's CI starts its documented development container in an empty checkout. ([W#5], [E#12],
  [E#78], [H@3780a85])
- **Require the checks on the main branch, and plan for changes that skip them.** The terminal
  client did it after a merge had slipped through, and is still the only one. But a change to
  documents alone starts no build. For the one since then, somebody had to start the build by hand,
  and then again, because no macOS machine came. Let a small job run and pass for such changes. For
  a private repository GitHub offers this [only on a paid
  plan](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
  A person's approval before a release needs [a public repository or the Enterprise
  plan](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments).
  The Android client's plan counts on both, and its repository is private and on the free plan. The
  repository of the shop's Android app is private and on the free plan too. ([T#50], [T#56], [A#3])
- **Let each step stop only what it started, and check that it has stopped.** The first two red runs
  of the website's own CI were of this kind. A server started through `npm` outlived its step and kept
  the port, and a clean-up took away the container that the next step needed. ([H@9b57ffc],
  [H@7fb278e])
- **After an outage, start CI by hand on the commit you are going to merge.** GitHub was down for
  almost three hours, and the website's last fixes had no run. ([H#9])

**Avoid**
- **Test suites that CI never runs.** The web client's 2,395 picture tests and 313 end-to-end tests
  run only by hand. All 59 finished CI runs of two weeks were green while one of those tests failed
  about half the time. The rule was written when there were few, and nobody looked at it again. The
  server shows it can be done: all of its 299 tests run on every pull request, on two versions of
  Ubuntu, in about 8 minutes. The website runs nearly all of its 716 browser tests twice in each
  run, on the built pages and on the finished image. The usual run takes 9 minutes. In the shop
  backend CI runs only the tests that go through HTTP. The unit tests, among them those of the rate
  limits, run by hand. **Still happening (W, B).** ([W#9], [W#23], [W#81], [W#88], [S#33], [H#3],
  [H#16], [B#40], [B#46])
- **Getting used to red.** With the desktop client's CI failing on a full storage quota, the main
  branch had no green run for three weeks, during which two pull requests and several dependency
  updates landed. Its newest commit is red today for a missing runner. The web client was red after
  two merges in one day, nobody re-ran either, and publishing was skipped both times. The engine's
  newest commit is red for a missing runner too. The last four red runs on its main branch were
  never started again; the three before them were. **Still happening (D, W, E).** ([D#23], [D#24],
  [W#84], [W#86], [E@77d0af5])
- **Merging before the checks are green.** It happened 15 times in the desktop client from September
  to November. It has nearly stopped, but only by habit in eight of the nine projects that have CI.
  In the engine it happened once in 32 merges since October. In the terminal client it happened six
  times in 44: three times when nothing could be built, twice without the macOS build, and once by
  [auto-merge](#github-actions). In the shop backend 12 pull requests were merged within five
  minutes of being opened. Its CI takes three to nine. GitHub no longer has those runs, so nobody
  can say which were green. In the shop frontend 19 were merged within five minutes, with a CI that
  takes two to seven. ([D#6], [D#17], [D#23], [D#43], [W#86], [E#98], [T#14], [T#40], [T#42],
  [T#49], [B#15])
- **Pushing features onto a red build.** One pull request stayed red for twelve days, over five
  runs, and a new failure would not have stood out. ([D#54], [D#178])
- **Running a build with no limit on parallel jobs.** It shut a CI runner down again and again with
  no error in the log, and it freezes a desktop. Always give a number. ([D#44], [D@126f5d4])
- **Self-hosted runners as a quick way out.** Of 59 runs, 20 were green. The machines went offline
  unnoticed, and the whole set-up was deleted after eleven weeks. ([D#18], [D#62])
- **Letting billing stop CI unnoticed.** A failed payment or spending limit failed every hosted run
  for four days, and the project first took it for a used-up quota that would reset. In the terminal
  client the same thing stopped every build from 6 to 24 September at least. Three pull requests
  were merged without one, two versions were never published, and a third came a week late. ([D#18],
  [T#14], [T#15], [T#16])
- **Debugging a CI machine one push at a time.** Get the build working on the machine first.
  ([D#18])
- **Downloads without a retry.** One server error failed three builds in a day, after their tests
  had passed. The website's CI fetches the browser and its system packages twice in every run.
  **Still happening (D, H).** ([D#115], [W#7], [H#21])
- **Fixed ports in tests.** In one day 3 of 14 CI attempts failed because port 443 was taken, and
  that test didn't even need it. Two test runs on one computer clash in the same way. Let the system
  choose a free port. **Still happening (W).** ([W#80], [W#84], [W#86])

## Testing

**Do**
- **Break the code on purpose and watch the test fail.** No other habit found more weak tests:
  removing the wait from a function failed nothing, and deleting the link the whole window depended
  on left 137 tests green. The web client's pull requests say how many new tests fail without the
  change, such as 22 of 23. The server's list each fault that was tried and the test that caught it.
  ([D#7], [D#13], [D#173], [W#56], [W#67], [S#9], [S#27], [E#8], [E#91], [T#9], [T#31], [T#36],
  [T#51], [H#9], [H#12])
- **Check that the interesting state was reached before you assert about it.** "The hand is empty"
  passed because no cards had been dealt yet. A check that nothing broke the security policy also
  passed on a page with no policy. The engine's test of drawn games counts the draws it saw, and
  fails if there were none. None of 60 seeded games in the terminal client ended in a draw, so the
  words for a draw have a test of their own. ([D#4], [D#13], [W#5], [W#8], [E#13], [E#20], [T#12],
  [T#36])
- **Make a broken test fail, not hang.** Give every wait a deadline, and a rescue that doesn't use
  the code under test. Stop and join threads before asserting. ([D#13], [D#17], [D#20])
- **Drive the real input path and the real app.** Hundreds of green tests missed focus and keyboard
  bugs that one scripted run of the real window showed. A script can keep a keyboard-only test from
  using the mouse. In the terminal client a pause for the Enter key was skipped for two months. The
  tests fed the game from a file, and there it never waits. It was found while recording pictures
  for the README. The website's tests pressed buttons by script, and the owner's phone showed that
  the first tap after a swipe did nothing. A test with real touches failed as it should. ([D#15],
  [D#36], [D#37], [W#8], [T#19], [T#21], [H#7])
- **Make a stand-in as awkward as the real thing.** The usual in-memory input would have hidden that
  skipped pause, because it says what is waiting to be read and a real terminal doesn't. So the test
  has an input of its own, which behaves like the terminal. ([T#21])
- **Build a repeatable screenshot tool before the first visual change.** Play a fixed scenario, pin
  every setting, and include rare states: a face drawn upside down passed because no picture showed
  it. ([D#25], [D#32], [W#3])
- **Compare many states before and after a visual change.** Ninety rendered tables proved that only
  one element moved. Where pixels are noisy, compare places and sizes. Leave nothing out: the one
  scene a comparison skipped held the fault. The website draws the mock-up and its own page in the
  same browser, and compares every box and every line of text to a fifth of a pixel. ([D#197],
  [W#54], [W#82], [H#4], [H#9])
- **Slow things down on purpose to find flaky tests.** Adding 50 ms to each paint gave the exact CI
  failure, and later proved the fix. In the web client a delay after every click turned one reported
  failure into seven. Make it a regular check: the next feature brought the same race back.
  ([D#201], [W#81], [W#82])
- **When a test fails on one system only, or only now and then, look for a real bug first.** Two of
  five such layout failures were faults in the app. Then force that system's condition at home: its
  font, its slow paint. A test noted as unreliable in two phases had found a real keyboard fault,
  which shipped in three releases. In the shop frontend a test failed only on CI. The one before it
  had ended while its request was still running, and the late answer changed what both shared. Wait
  for such a request before the test ends. ([D#37], [D#179], [D#26], [D#201], [W#23], [F#45])
- **Run each new or changed browser test 20 times before you merge it.** The website does, up to
  6,880 runs for one pull request. One test had failed 1 time in 10, and after its first fix still
  once in 360. ([H#7], [H#9], [H#12], [H@d4a3adc], [H@d759dac])
- **Run tests in random order, and put back whatever a test changes.** A leftover mouse position, a
  language and a fake touch device each broke later tests. ([D@941906b], [D#54], [B@369a49e])
- **Fix every random input, and let tests set the clock.** Fix the surroundings too: window size,
  language and the settings that programs read from the environment. A date in the test data is such
  an input too. In the shop frontend a made-up list ended on 14 October, and from the next day on
  the tests saw an expired one. ([D#40], [D#195], [W#57], [S#18], [E#5], [T#34], [F#46])
- **Find things in tests through a helper that fails that one test by name.** An unchecked lookup
  crashes the whole run, and the tests after it never report. ([D#132], [D#150])
- **Test with requests that fail, hang and crawl.** More than 2,000 tests were green against a
  perfect local server while one lost request left a playing card blank until a reload. It showed
  only on a slow connection, in real play. On a slow connection the website showed one screenshot
  under the next one's caption. ([W#43], [W#45], [H#7], [H#12])
- **Let the program tell the test what there is to test.** The shop backend has a test that
  strangers are refused. It goes through a list written by hand, with 44 of the 79 addresses that
  need a login. The two that forgot the check aren't on it. FastAPI can list its own addresses
  (`app.routes`), so the test can go through all of them and name only the public ones. Such a test is now
  written. On its first run it named exactly those two. Two older tests turned out to have used them
  without a login all along, and passed. **Still happening (B).** ([B@81898ac], [B@91324f8])
- **Test a rule over a whole range, not at a few chosen sizes.** A new button broke a line in 236 of
  5,952 window sizes. One rule replaced hundreds of expected values: a window resized to a size must
  look like one opened at that size. Vary how much there is to show, not only the window: the
  Android client's plan tests every window, table and text size, and leaves out the number of cards,
  [which is what breaks its layout](#interface-design). ([W#77], [W#72], [E#61], [E#64], [A#1],
  [A#2])
- **Check a port against the original's own answers.** A small program ran the original layout code
  and wrote 140 results, which the port in another language must match. The server plays the desktop
  client's screenshot games with the same seed, and a test compares the result with the committed
  files. When the game loop moved into the engine, the old loop and the new one ran side by side for
  a while and had to play the same games. That caught a planted fault which every recorded game had
  missed. ([W#71], [S#9], [E#8], [E#20])
- **Let a crowd of badly behaved clients loose for an hour.** They close tabs, go silent, answer
  late and come back, and the test fails when a game stalls. It found no fault in the server and
  four in itself. It also never tried a silent client, because its library answered the server's
  pings by itself, until a review noticed. ([S#8], [S#29])
- **Store a few whole runs with their exact results.** They catch what a loose test lets through,
  such as a player that gets 15% worse and still wins. Work the first results out by hand. When one
  moves, the commit says why. The terminal client stores everything that one game prints, 23,112
  lines. Reading the first copy showed 122 requests to press a key that nobody had to press. One run
  doesn't prove that an update changed nothing: that game stayed the same with a new engine, and 11
  of 200 others didn't. ([E#5], [E#11], [E#19], [E#49], [T#34], [T#35], [T#57])
- **Prove that a clean-up changed nothing.** Take the strongest proof you can get: the compiled
  files are the same byte for byte, the code is the same with its comments removed, a thousand fixed
  games end the same, or every possible input gives the same answer. The engine used all four, and
  made sure that the comparison fails when something does change. The terminal client compared all
  15,668 lines of a game before and after each step of a large rework. A watched game never shows
  the screens where a player types, so those were compared separately. ([E#8], [E#64], [E#65],
  [E#67], [E#74], [T#6], [T#8], [T#9])

**Avoid**
- **Tests that cannot fail.** Look for a loop over an empty list, a comparison with the code's own
  formula, a disabled control that "did nothing", a tolerance wider than the fault, a clock that
  stops before the event, and a test that ends in "success" whatever happened. The server had one in
  each of three pull requests, and reviews found them all. The engine's check of 2,000 games asked
  the rules code itself which cards were allowed. In the website a check for an address that ends in
  `/about/#rules` also accepted the English page, `/en/about/#rules`. A test with an English title in it checked nothing on the
  Romanian page. One of the shop backend's accepts either a proper refusal or a crash of the server,
  and calls both "acceptable". The one test that CI runs in the shop's Android app is the
  template's: 2 + 2 is 4. ([D#23], [D#34], [D#142], [W#45], [W#47], [S#8], [S#11], [S#27], [E#5],
  [E#91], [H@a304204], [H@1ddc119], [B@7980cb8], [M@2a66199])
- **Expected values copied from what the code prints.** A screen reader heard the score from before
  the round, in every release from 1.0.0 to 1.2.1, and the unit test expected exactly that. Work out
  the right answer yourself. ([W#85], [W#87], [E#5])
- **Proving again and again that a flaky test is not your fault.** One was reported as unrelated in
  eight pull requests over a month, with hundreds of repeat runs. The cause was known by the fourth.
  The fix was to poll one value. Give each flaky test an issue: noted only in a long plan, another
  was later said never to have failed. In the server, a plan noted a failure as seen once and "not
  since". A week later the test failed 5 of 15 runs, and the fix took six lines. Five pull requests
  of the shop frontend say that six tests fail "only in my sandbox". The project's own plan, two
  weeks older, says that six such tests hang on Node 25, and pass on 24 and 26. **Still happening
  (F).** ([W#17], [W#61], [W#72], [W#79], [W#81], [S#18], [S#21], [S#26], [F#48], [F#49], [F#52],
  [F#53], [F#54])
- **Taking matching pictures as proof of matching behaviour.** Eight dialogs matched the original
  almost pixel for pixel, and three of them behaved differently. ([W#7])
- **Tests that depend on speed.** Wait for the event, not for a time. Fixed waits grow: from 246 to
  324 lines in the desktop client in twelve days, and from 23 to 53 in the web client in five weeks.
  An event is not enough either if it passes quickly: wait for "this or anything later", or make the
  app hold still. The server has 52, and most are stretched on slow builds or are part of what is
  tested. The website has 23, mostly to see that nothing happens. **Still happening (D, W).**
  ([D#163], [D#201], [W#9], [W#81], [S#26], [H#7])
- **Helpers that skip what they cannot find.** A renamed button then tests something else in
  silence. **Still happening (D).** ([D#156])
- **Exact sizes or colours of text.** Fonts and smoothing differ on each system. Assert the property
  you want, such as "it wraps". The same holds for other checks: "errors are not cached" was first
  too loose and then too strict. ([D#54], [D#178], [D#179], [W#5])
- **Inputs that match the defaults, or only one variant.** Every test of a time estimate used one of
  the two game types, so nobody saw that the other was wrong. A hint was tested only where the
  browser has full screen, and broke where it has none. Two versions of a file with the same length
  could not show that a copy was cut short. A test against mixing up two orders used a card with the
  same place in both. ([D#17], [D#190], [W#86], [S#13], [E#64], [T#52])
- **Testing only at the fastest setting.** One bug existed only with no delay, another only with the
  normal delay. At top speed the web client skips its animations, so a test "with the cards flying"
  proved nothing. ([D#22], [W#3])
- **Ignoring a jump in running time.** A suite that went from 0.6 to 10.8 seconds was hiding a
  deadlock that "passed" on a timeout. Slow tests in the web client led to code that was made five
  times faster. ([D#6], [W#74], [W#79])
- **Testing an easier claim than the one you make.** The engine's computer player comes in four
  strengths. The test checked one of them, against simple opponents, so it stayed green while the
  strongest played worst. In the shop backend a test sends the same login token three times at once.
  Its comment says that all three may succeed, which is the fault it was written for, and it checks
  only what holds afterwards. ([E#14], [E#81], [B@c6fb41f])
- **Asking somebody else's server in every test run.** Each full run of the website's tests asks
  GitHub about every download file. After about ten runs in a day GitHub refused requests from the
  owner's network, their phone included. Keep such a check in CI only. **Still happening (H).**
  ([H#9], [H#21])

## Comments and documentation

**Do**
- **Set the comment rule before the first code, and check it by script.** Without one, the desktop
  client's comments reached 7,808 lines for 13,131 lines of code. Cleaning up took 20 pull requests.
  The web client had the rule in its agent instructions from the first commit, and has 2,706 comment
  lines for 18,350 lines of code. It has no script, so the limit on length has started to slip. The
  server has 767 for 7,563 without a script either, but reviews had to shorten or correct comments
  in at least four pull requests. In the engine the owner asked for it in two reviews in August, and
  it was written down two months later. Since then it has held without a script: of 220 comments
  longer than three lines, three are newer than the rule. The terminal client has had the rule since
  October, also without a script: 39 comments are longer than three lines, all of them begun before
  it. The website had it from the first commit: 935 lines for 15,305 of code and tests, and only
  four comments longer than three lines. ([D#49], [D#85] to [D#94], [D#134] to [D#148], [W#1],
  [S#13], [S#18], [S#23], [S#27], [E#5], [E#7], [E#43], [T#26], [H#1])
- **Say why, in one to three lines, next to the code it explains.** Give the reason itself; a
  pointer to another comment breaks when that one changes. ([D#71], [D#88])
- **Be exact in a comment on a line no test covers.** It is the only protection that line has. One
  rewording made a needed line look redundant. ([D#127])
- **Review a rewritten comment like code, and prove that only comments changed.** Compare the files
  with comments stripped. Every clean-up still needed corrections. No script can see an untrue
  comment, so have the reviewer check each changed one. In the terminal client four clean-ups in a
  row needed a second commit, because the new comments weren't quite true. ([D#90], [D#92], [D#146],
  [W#45], [W#56], [E#67], [E#68], [T#40], [T#42], [T#43], [T#52])
- **Keep a changelog written for users, and fail the version bump without an entry.** The web client
  has seven version tags and neither a changelog nor release notes. The server has four tags and no
  changelog either. The engine's changelog says for each removed name what to write instead. The
  terminal client has one, but the pages of its 21 releases are empty, and it describes two versions
  that were never published. The website's CI refuses a version that has no entry. The shop backend
  is at 6.4.0, with no tag, no release and no changelog. The shop frontend's changelog stopped in
  October 2025 at version 2.35.0, and it is now at 4.1.0. **Still happening (W, S, T, B, F).**
  ([D#170], [W#88], [S#33], [E#65], [E#77], [T#15], [H#16], [F@afb5991])
- **Make documentation pictures with a script, and run it for each release.** Pictures taken by hand
  were all out of date, and remade ones went stale within days. The website copies its pictures from
  the other projects with such a tool. It was last run on 8 December, and the desktop client has
  replaced all eight of its pictures since. ([D#182], [D#200], [T#20], [T#22], [H#3], [H#16])
- **Document every check in the README, not only in the agent instructions.** ([D#118])
- **When you split a document, keep its section numbers.** The server's plan left a pointer at each
  place that moved, so its old numbers still fit. The part that moved got new ones, and every
  reference to it in the Android client's plan had to be changed. ([S#3], [A#5])

**Avoid**
- **History in comments.** Phases, plan sections, pull request numbers, dates and "used to" belong
  in commit messages. They mean nothing to a reader without the plan. In the engine's first review
  the owner asked what such a comment means once the plan it names is deleted. The plan was deleted,
  and some of those comments stayed until December. ([D#70], [D#89], [E#5], [E#55], [T#42], [T#43],
  [B#45])
- **Capitals for emphasis.** About 735 comment lines opened in capitals, so the few that prevent a
  crash did not stand out. ([D#71], [T#52])
- **Counts, measurements and line numbers in documents.** Test counts had to be corrected in five
  phases in a row. Name functions, not lines. A commit named as the starting point was out of date
  within a day. ([D#33], [D#161], [W#6], [E#68], [E#91])
- **Documents nobody updates when things change.** In the desktop client one still opens by saying
  that CI cannot be relied on, and the agent instructions name a branch that no longer exists. The
  Android client's plan says that the server isn't built, and the server went live about two weeks
  later. Two documents it points to have moved since, and the texts to translate have grown from 211
  to 433. The website's plan says that its daily job has never run by itself. It ran three hours
  after that was written, and every day since. The shop backend's README shows a badge for a
  workflow that doesn't exist. Its security document says that a login can't be ended early, which
  has been possible since February. The shop frontend's plan for search engines ticks off a sitemap
  with all products. The code for it was written, and nothing calls it. **Still happening (D, A, H,
  B, F).** ([D#161], [W#12], [W#28], [A#2], [H#21], [B#45], [F@5f05a1a])
- **A rule that holds only where the script looks.** In the desktop client comments in the code are
  at most three lines; the CI file, which no script reads, has nine longer ones, up to 31 lines.
  **Still happening (D).** ([D#136])
- **Making a house rule from one surprise.** Read the tool's manual first. Tests were renamed in
  four commits to avoid commas, which the test tool allows. ([D#28], [D#37])
- **Links to a working branch.** The Android client's plan links to the server's plan on a branch
  that was merged in November. The link still opens, and shows an old version. **Still happening
  (A).** ([A#6])

## Architecture and state

**Do**
- **Keep the rules in a library with no user interface, and let each client add its own
  presentation.** The server's core knows nothing of its network library, so most of its tests need
  no socket. The engine first left the order of play to each client: about 175 lines of rules in the
  terminal client, where no test could reach them. ([D#40], [S#5], [E#4], [E#8], [T#6], [T#11])
- **Give each fact one owner, and ask that owner.** Rebuilding "has play started" from side effects
  was wrong in three moments; the rules library already knew. Work out what follows from it each
  time you need it. The engine had its scoring rule written out four times, and one fix to a bonus
  had to be made in two places. The terminal client worked out the winner by itself, and named one
  of two players who had drawn. The website's pages and the check of its build ask one function
  whether a link leaves the site. The shop frontend first worked out the price per kilogram by
  itself. Now it asks the backend, so its page and the list that goes to Google can't differ.
  ([D#5], [D#31], [W#26], [W#87], [E#7], [E#13], [E#44], [E#52], [T#12], [H@9a25b21], [B#35],
  [F#47])
- **Use one named value where you have several flags.** "Is a game running" and "has a game ended"
  shared one flag, and both ways out of a finished game stopped working. ([D#17], [D#111])
- **Work out a shared state from all its reasons, in one place.** With one "paused" flag and two
  writers, closing one window can release the other's pause. One such case is still open. ([D#22],
  [D#107], [D#108], [W#7])
- **Make the wrong use impossible.** Return the pair as one object, use an optional and not a
  special 0 for "none", and let the compiler compare whole structures. In the engine one call
  replaced four that had to come in the right order, after three reviews in a row had each found
  another wrong order. But a special number for "no card" is still used there without a check in one
  place. **Still happening (E).** ([D#23], [D#26], [D#32], [E#5], [E#9], [E#10], [E#16], [T#38])
- **Share code at the second copy.** By the fourth, the copies had different bugs. Where two files
  must hold the same setting, let a test compare them. The server's test names the few settings that
  may differ. In the shop frontend three pairs of pages are 80 to 86% the same, line by line, and no
  link leads to one of the six any more. ([D#32], [D#35], [W#13], [S#13], [T#9], [F@7bdb4df])
- **Split a large class in small steps, and leave the tests untouched as proof.** Four moves, with
  no bug found in any of them. ([D#107], [D#111], [D#112], [D#115])
- **Clean up user input once, in one function, before comparing or storing it.** "Ana" and "Ana "
  were two players. Inner spaces and two Unicode forms of one letter were the next cases. The server
  leaves this to a Unicode library. The terminal client ignores capitals only in the letters A to Z,
  so "Ștefan" and "ștefan" can sit at one table. **Still happening (T).** ([D#155], [D#169], [S#7],
  [T#41])
- **Store stable names, never the number of an enum.** Inserting a value renumbers the rest.
  ([D#23])
- **Give each new stored field a default.** The check on saved settings refused any shape it didn't
  know, so two new required fields would have thrown away every player's setup. Planning caught it.
  ([W#35], [W#61])
- **Name a field for the moment it is true.** `total` in a message meant the total before the round. Two
  of its three readers added the round, and the third said the wrong number. ([W#85])
- **Decide the time zone of every stored time, and write it into the name.** In the shop backend
  some times are in UTC, some in Romanian time and some in the container's, and none of them says
  so. A valid login looked expired, because UTC was compared with local time. The next delivery day
  is still worked out from the container's clock, which runs on UTC. So in the first two or three
  hours of a Romanian delivery day it still names that same day. The shop frontend showed wrong
  times in its list of logins, because a browser reads a time without a zone as local. **Still
  happening (B).** ([B@7e455b1], [B@2c1bba4], [B@de6e042], [F@23799ed])
- **When something is set up wrongly, stop at once and name the cure.** A computer player that
  nobody had registered played on from default values. The error came several layers away and said
  that a card was not allowed. Now it refuses to play and names the function to call. The shop
  backend doesn't start in production with an unsafe setting, and its message says how to find the
  right value. ([E#15], [E#97], [T#15], [B#40])
- **Count how often a fallback is used, and test that a healthy run never needs it.** Otherwise it
  hides the fault it covers. ([E#20], [E#23], [E#29])

**Avoid**
- **The same formula written by hand in two apps.** The time estimate was wrong in both, and each
  needed its own fix. The desktop client and the terminal client also each have a copy of the order
  in which a hand is shown. **Still happening (D, T).** ([D#190], [D#192], [W#59], [W#60], [E#46],
  [T#25])
- **Closing a wrong formula after one fix.** The same estimate was corrected twice in a day and is
  still wrong for a third case. Check every input variant first. ([D#188], [D#191], [D#192])
- **A view that can show two sources and doesn't record which one it shows.** A window resize
  emptied the player's hand and stopped the game. ([D#15], [D#96])
- **Setting something up in one way and maintaining it in another.** Run the first value through the
  same code that handles changes. In the web client the first load, a resize and a late font each
  took another path than normal drawing, which made five faults in three pull requests. ([D#17],
  [W#74], [W#76], [W#79])
- **Adding one more variant without counting its cost.** The web client has five ways to draw its
  table, and every later feature pays for each. The tutorial took a second pull request of 2,970
  lines for the tables beyond the first. ([W#84], [W#86])
- **Telling things apart by their display name.** The rules library took any player whose name
  contained "LowRisk" for that computer player. So the server and the web client both had to refuse
  the name to people. The library has dropped the rule, and the server waits for that release. The
  shop backend reads a product's weight from the name of its unit, for a price per kilogram that the
  law asks for. It also decides whether an order needs an address by looking for words such as
  "livrare" (delivery) in a name that the owner types. Give each such fact a field of its own. The
  shop frontend asks the same question with other words than the backend: it looks for "livrare" and
  "curier" (courier). A way of delivery called "La domiciliu" would get no field for the address and
  then a refusal for the missing one. The plan for the shop's Android app says that some ways of
  delivery need an address, but not how to tell which. That invites a third version of the guess.
  **Still happening (S, B, F).** ([S#7], [S#34], [E#90], [E#97], [B#36], [F@12bad2b], [M@3ca70a3])
- **A clean-up that empties whatever folder it is given.** One tool removed every JSON file in the
  folder named on its command line, so a wrong folder would have lost the project's own. Delete only
  in the folder the tool owns, and only after the new files are written. ([S#9])
- **A hole in the product for the sake of its tests.** The shop backend looks up the session behind
  a login only if the visitor sends a second cookie. The comment gives the reason: "legacy test
  helpers". So a session that was ended goes on working for up to 30 minutes for whoever leaves that
  cookie out. Change the tests instead. **Still happening (B).** ([B@b75967f], [B#46])

## Concurrency

**Do**
- **Pass read-only copies between threads.** The window reads snapshots and never the running game,
  so neither needs a lock on shared data.
  ([decision](https://github.com/conectionist/romanian_whist_desktop/blob/master/docs/DECISIONS.md))
- **Tag each request with a number, and drop answers to old ones.** Otherwise a late click answers
  the next question. ([D#5])
- **Remember a cancel that arrives early.** If it can come before the thing it cancels exists,
  checking for null loses it. ([D#6])
- **Stop and join the old session before you replace what it uses.** ([D#6])
- **Hold work where it runs, not where it is shown.** A pause set by the window arrived after the
  worker had moved on, in two different features. ([D#22], [D#176])
- **Make a change true before you announce it.** The answer can arrive before your next line runs.
  "Play again", sent as soon as the game-over message came, was refused, because the flag was set
  just after the message. ([S#5], [S#6], [S#7])
- **Raise the flag first, then count.** A stopping server counted its games and then began to refuse
  new ones. A game that started in between was neither refused nor counted. ([S#18])
- **Write down in which order locks are taken, and which thread may wait for which.** The server's
  plan has seven such rules, and none of its reviews found a deadlock.
  ([rules](https://github.com/conectionist/romanian_whist_server/blob/master/docs/server-plan.md#46-threads-and-locks),
  [S#5], [S#8])
- **Decide what a callback may do, and refuse the rest.** In a first version of the engine's, a
  callback could start the running game again, or change the list that was being called. ([E#8])
- **Look for a stop at every point where work can pause.** The engine first looked only between
  tricks, so a stop during the last one still scored the round that it should have dropped. ([E#8])

**Avoid**
- **Calling out while holding a lock.** A handler that answered at once deadlocked the program.
  ([D#5])
- **Letting go of a pause to take it again.** The worker wakes in the gap. Take the new hold before
  you release the old. ([D@18806b9])
- **Dropping queued events without doing their clean-up.** ([D#36])

## Clients and servers

**Do**
- **Before you show an answer early, list every way the wait can end.** Accepted, refused, answered
  by a timer, overtaken, the game over, the connection lost. Each turned up as a bug of its own, in
  four reviews in a row. ([W#3], [W#7])
- **After a reconnect, drop everything that waited for the old connection.** Three buttons stayed
  disabled for an answer that could no longer come. ([W#7])
- **Expect a question and its answer to cross on the way.** A player who had just moved was told
  that they had not answered. Number the questions. ([W#26], [S#27])
- **Treat stored data as input that can be bad, and never retry without a pause.** A damaged token
  made the client wait for ever, and the first fix could reconnect in an endless loop. ([W#3])
- **Show a refusal only where it was asked for.** Any server error appeared in whichever form was
  open. ([W#7])
- **Log a message you don't know.** The client dropped a new kind of message without a word, and
  both sides still had the same protocol version. ([W#26], [S#27])
- **Think of proxies and tests when you limit by address.** Behind a proxy that the server doesn't
  trust, all visitors count as one. The tests, all on one address, hit the new limits four times.
  Count from the right of the list of forwarded addresses, because a client can write the left part
  itself. The shop backend did read the left part for nine months, so a made-up address with each
  try got past the limits on orders and logins. Its first correction trusted a proxy at 127.0.0.1,
  where a proxy outside the container never is. With IPv6 one visitor has very many addresses, so
  count the network (`/64`). **Still happening (B).** ([W#13], [W#26], [S#18], [B@c49b85d],
  [B@7c1489f], [B#40], [B#46])
- **Keep example messages in one place, and test both sides against them.** The server has a real
  sample of each kind of message, checks them all on every run, and can write them again. ([W#3],
  [S#5])
- **Limit each thing a visitor can hold, by what it costs.** All games counted alike towards a limit
  of 40, but ten fast ones took 88% of the machine. The load test had shown it, and 1.0.0 went out
  with it. ([S#18], [S#19], [S#23])
- **Try every limit by leaving, by staying and by coming back.** Abandoned games filled the places.
  Then, with only the games in use counted, one address could have held many by leaving each and
  returning later. ([S#18], [S#27])
- **Give every wait on a person an end.** An open browser tab answers the server's pings by itself,
  so a game waited for ever for a player who had gone, and kept its place. The server now asks "are
  you still here?". A table where no game is running still waits for ever. **Still happening (S).**
  ([S#25], [S#27], [S#28])
- **Let a stopping server finish, but wait only for work that someone is at.** It refuses new games,
  tells everyone, waits up to 15 minutes, and then stops without an error. Waiting for abandoned
  games too would have made most updates last the full 15. It was tried on the real machine with a
  live game. ([S#18])
- **Decide which side ships first when both must change.** A new message that old clients can
  ignore: the server first. A rule that both sides check and that is to be dropped: also the server
  first, or people pick something that it then refuses. ([S#27], [S#34])
- **Give every order a number made by the client, so that a repeat can be told from a second
  order.** The shop backend takes an order for a repeat when the name, the products and the
  quantities are the same. Two customers with the same name and the same basket count as one,
  although their phone numbers differ, and the page tells both that all went well. *Precaution.*
  **Still happening (B).** ([B@7e33c80], [B@b9ce634])
- **Let the server accept the previous version of an installed app.** A web page that was left open
  can reload itself after an update. People update a phone app days or months later, and some never
  do. The server accepts exactly one version of its protocol today. The Android client's plan asks
  for two, and for a page that says "Update needed" to anything older. The plan for the shop's
  Android app doesn't mention it. *Precaution.* ([A#3], [M@3ca70a3])
- **Give an upload a longer time limit than a question.** The shop frontend gave everything ten
  seconds. Uploads of pictures on slow connections were cut off, and the message didn't say why.
  ([F@dd6cc35], [F@2a0f4d7])

**Avoid**
- **Giving up the old thing before the server has accepted the new one.** Starting a new game left
  the old one first, so a refusal cost the player both. Plan one request that replaces. **Still
  happening (W).** ([W#7])
- **Rewriting the server's checks in your own words.** The client refused names that the server
  accepts. The shop frontend copied the limits on lengths by hand and had to correct them twice. It
  also guessed the names of fields, and had to correct them three times. FastAPI describes its
  answers and limits in a file, and a tool can make the TypeScript types from it. Where a check has
  to exist twice, give both the same test cases. The plan for the shop's Android app does that for
  its rules on passwords. **Still happening (F).** ([W#7], [S#34], [F@339d855], [F@9887b0f],
  [F@d63f46f], [F@1ef4846], [M@3ca70a3])
- **Taking an answer you don't know for good news.** The shop frontend reads every refusal with
  status 409 that it doesn't know as "already ordered", so as success. Each new kind of refusal in
  the shop backend now has to stay away from 409. Treat the unknown as a failure, and give each
  refusal a code of its own. **Still happening (B, F).** ([B@097e828], [B#41], [B#42], [F@b3ecb24],
  [F@a8d31ba])
- **A list that is cut short without a word.** The shop backend gives at most 100 entries unless it
  is asked for more, and its answer doesn't say that there are others. New lists then didn't appear
  in the shop frontend. The limit was raised for four kinds of list, one at a time, up to 1,000.
  What to bake for a day is still added up in the browser, from at most 250 orders. Let the server
  send the total number and do the sums, and show a warning when something is missing. **Still
  happening (B, F).** ([F@8d58b3b], [F#16], [F@d1f3739], [F@388117a], [F@e59a702])

## Libraries that other projects use

**Do**
- **Let the user set it up in one call, and check everything before changing anything.** A refused
  setup then leaves the object as it was, ready for another try. ([E#9], [E#48])
- **Pass one structure to the functions that others write for you.** A new parameter breaks every
  one of them. A new field breaks nobody. ([E#2], [E#3])
- **When a function's meaning changes, remove its old name.** Every old call then fails to compile.
  One of them really was wrong, and nobody would have noticed. ([E#8])
- **Keep an old name working until the next major version, then remove all of them together.**
  ([E#63], [E#65], [E#77])
- **Compile the clients against a change before you release it.** The engine does this by hand. For
  the server it reached 12 of 62 files, because the other libraries were missing. ([E#76], [E#77])
- **Turn what works by accident into a promise, with a test, before a client relies on it.**
  ([E@cef69bc])

**Avoid**
- **Letting a breaking change hold back the fixes before it.** Since 17 December the engine's main
  branch has fixes that make its computer players much stronger. A change that breaks its users
  followed on the 19th, so the next release can only be 7.0.0, and no app has the fixes yet. Release
  first, then break. **Still happening (E).** ([E#83], [E#85], [E#95], [S#34])

## Dependencies

**Do**
- **Pin to a released version, and name it in the commit.** "Update to latest" tells a reviewer
  nothing. Three updates in the terminal client say only that. ([D#24], [T@7c6d85a])
- **Use the latest released versions of libraries and frameworks unless there is a good reason not
  to, and write down each exception.** This matters most at the beginning of a project, before
  features depend on older behaviour. Update everything in a commit of its own before you start on
  a feature. The website does it before each phase. Its one exception, TypeScript 6 in place of 7,
  has its reason in the plan and what would end it. The plan for the shop's Android app keeps the
  Kotlin version of 2025 for its first phase. There is no easier time to update than before the
  first code. ([H#4], [H#9], [H#16], [M@3ca70a3])
- **Put a breaking update and the code that follows it in one commit.** The terminal client's first
  CI run was red on all three systems for want of this. ([D#24], [T@de1fe98])
- **After an update, search for what you wrote about the old version.** One rename left six wrong
  texts. In the terminal client several comments gave a reason that the engine's new version had
  made untrue 12 weeks earlier. ([D#24], [S#33], [T#40])
- **Build with the oldest version you claim to support, or raise the claim.** Twice, the stated
  minimum did not build. ([D#12], [D#42])
- **Prove that a setting does something before the interface describes it.** Three tooltips
  described options the library never read. Running it with the option on and off showed that. In
  the server, a test checks that each setting in the file reaches the code that uses it. The engine
  had three settings that nothing read, and its own documents described all three. ([D#24], [S#27],
  [E#36])
- **Merge the dependency's change first, then point at the merged version.** ([D#55], [D#56], [W#1],
  [W#21], [S#21], [S#22], [T#4], [T#6], [T#8])
- **Import shared content with a tool that writes down its source commit.** A test proves that the
  file is what the tool writes, and the project's own texts stay in another file. The website's
  reads the main branch of the other project, because the folder on disk may be on another one.
  ([W#8], [W#51], [H@21d616e])
- **Check that a submodule is at the recorded commit, not only that it is there.** A test failed on
  one computer because of an older copy, and nothing said so. ([W#30])
- **Try out what you assume about a new library before you build on it, and keep the trials as
  tests.** The server tried four assumptions about its network library in the first phase. Two held,
  one had three limits that changed the design, and one was wrong. ([S#2])
- **Let CI fail on a known serious fault in what you ship, and look each month.** The shop
  frontend's CI prints "40 vulnerabilities (3 low, 11 moderate, 23 high, 3 critical)" and stays
  green. Some are only in tools for building. At least one library that customers load, axios, has
  security updates waiting. It can be done fast: when React had a serious fault in December 2025,
  the update was in the next day. **Still happening (F).** ([F@02a35a8], [F@0601c02])

**Avoid**
- **Packages that nothing uses.** The shop frontend lists three that no file imports. One of them
  has known faults, and its newer versions are no longer published on npm. A tool such as `knip` finds
  them. **Still happening (F).** ([F@0601c02])
- **Working round a lock file that doesn't fit.** The shop frontend's image is built with `npm install`, "to
  handle out-of-sync lock files". So each build may take other versions, and nobody sees that the
  file is wrong. Use `npm ci`, which stops, and repair the file. **Still happening (F).** ([F#44],
  [F#46])

## Releases

**Do**
- **Start the packaged app on a clean copy of each system before publishing.** A version whose tests
  were green everywhere started on none of a user's three machines. Six separate start-up faults
  turned up over the releases. The web client does this for its image: CI starts it with the server,
  plays a game and stops it. So does the server. The shop's Android app was published in files that
  [no phone can install](#android), and CI was content. ([D#52], [D#47], [D#60], [D#62], [D#65],
  [D#59], [W#5], [W#13], [S#13], [S#18], [M#2])
- **Keep the clean machine truly stock.** The new test installed one extra library, which hid the
  very bug a user had reported, and one more broken version went out. ([D#62], [D#65])
- **Build on the oldest system you support.** ([D#57], [T#55])
- **Look inside the package, both for what is missing and for what should not be there.** Found so
  far: 88 files where 11 were needed, a system file copied from the build machine, and 4.3 MB of
  images nobody loads. ([D#2], [D#60], [D#173])
- **Count the files of a release, and look at what each one is.** The Linux and the Mac program had
  the same name, and one overwrote the other on the way to the release page. Eight releases of the
  terminal client had one file for both: four times the Linux one, four times the Mac one. The last
  of them was the Mac program with the end of the Linux one behind it. ([T@44da14a])
- **Make every package format from the same files, and compare them.** ([D#68])
- **When users cannot start the app, ship that fix first.** The version after the report changed a
  scoring rule; the first fix came eight days after the report. ([D#52], [D#56], [D#63])
- **Publish GitHub releases when a version tag is pushed, not on every commit.** Otherwise a push to
  the main branch can publish unfinished work or documentation-only commits, or overwrite the same
  release again. In the shop's Android app every push to the main branch published until 25 December
  2026, when it switched to publishing only on a version tag. ([M#2], [M@edde2ce], [M#3])
- **Refuse a release whose tag is not the version in the code.** The terminal client's CI makes the
  tag itself, from that version. ([W#46], [W#88], [S#13], [T@9e78ddb], [H#3])
- **Give the release its slow tests, and run it on the real machine, before you tag it.** The
  server's 1.0.0 had already run on its real machine, where the owner tried an update in the middle
  of a game. Its 1.1.0 had the sanitizers and an hour of misbehaving clients first. The website ran
  on its server before it got its number, and a fault that only the owner's phone showed was fixed
  first. ([S#18], [S#29], [H#19], [H#21])

**Avoid**
- **Publishing within minutes of a large merge.** Three releases of the desktop client went out 15
  to 20 minutes after their main change was merged, one with a visible bug. Use the merged version
  for a day first. The web client's 1.0.0 was tagged 15 minutes after 63,970 lines reached the main
  branch, and four versions went out in 22 hours. The terminal client's 1.1.0 came out two minutes
  after a merge of 2,609 lines, with two faults that players saw for two and three months. **Still
  happening (D, W).** ([D#177], [D#181], [D#186], [W#16], [W#17], [W#45], [T#1])
- **Forgetting that a merge publishes.** One merge that "should publish nothing" released an empty
  window as v0.1.0. If merging a version number publishes, keep that change in its own small pull
  request. In the server, a run started by hand could have moved the `latest` tag. Now only a push can.
  The terminal client's pull requests say it in bold: merging this publishes. In the shop's Android
  app every push to the main branch published, one that changed only documents too. Its v1.0 came
  out nine minutes after a merge, and is an app that only greets. Since 25 December 2026 only a
  version tag publishes there. ([D#2], [S#13], [T#15], [T#16], [M#2], [M@edde2ce], [M#3])
- **Leaving the version out of the app.** A user who reports a problem cannot say which one they
  run. The web client shows its version and commit, and marks a build made from changed files. The
  terminal client prints its own version and the engine's. The website shows both in its footer.
  **Still happening (D).** ([D#102], [W#13], [T@20c693a], [H#3])
- **Publishing a second build and not the one you tested.** The server and the web client test one
  image, and then build it again to publish it. A newer base image or package can slip in between.
  The website builds the image, tries it, and then pushes what the same builder still has in its
  cache. The shop backend tests one image and then builds two new ones, for two kinds of processor.
  The shop frontend does the same. *Precaution.* **Still happening (W, S, B, F).** ([S#13], [H#16],
  [H@a777d0d], [B@a7124bc])
- **A way back that nobody has tried.** The shop backend's script for returning to an older version
  downloads the old image, names it `latest` and starts the compose file. That file builds its own image
  from the source, so the new version starts again. The script then asks an address that has
  answered 404 since January. Go back once on purpose, before you have to. It was copied from the
  shop frontend, whose own has the same fault, and stops the running page before it starts. **Still
  happening (B, F).** ([B@692364d], [B@4a3430e], [F@57cb129], [F@6ed4cf5])
- **Filling the same release again.** In the shop's Android app the version never changed, so until
  25 December 2026 every push put its files into v1.0 once more. The tag stands at a commit of 2
  November 2025, and the notes name one of 4 November. Four of the eight files are left over from
  earlier names. Nobody can say what v1.0 is. Let CI publish only for a tag, and stop when the tag
  isn't the version in the code. The app's CI does both now. See also
  [images](#docker-caddy-and-deployment). ([M@edde2ce], [M@7056f83], [M@538bddc], [M#3])

## Performance and caching

**Do**
- **Measure in the real program, before and after.** Small benchmarks pointed the wrong way twice.
  The shop frontend tried to make phones load smaller pictures with four pull requests in one
  afternoon. None says which file a phone really loaded. The page [named widths that don't
  exist](#web-apps). ([D#28], [D#30], [F#24], [F#25], [F#26], [F#27], [F#54])
- **Measure before you accept or reject a performance finding.** One true finding cost 24
  microseconds a paint and was dropped. ([D#35])
- **Set a limit for the total, not only for each step.** Each phase added under 1 ms per frame, and
  together they went from about 7.5 to 9.5 ms. ([D#28], [D#34])
- **During a resize, stretch what you have and redraw when it stops.** 77 ms per frame became 7.5
  ms. ([D#28])
- **Find a server's limits with a load test on the machine it will run on.** Raise the number of
  users in steps, and stop when answers get slow, the processor is nearly full or anything fails.
  ([S#18], [S#19])
- **Check the measuring tool as hard as the code.** The load test first accepted steps in which
  games had failed. It also compared the memory of three kinds of game in one process, which only
  ever reports its highest use. The engine's first version compared players against opponents that
  change with the code being measured. ([S#18], [E#82])
- **Compare the first answer with the second.** The second comes from the cache by another path. In
  the shop backend the dates looked different there, and on one page they made the second request
  fail. ([B@ebc056d], [B@7e85d6b])
- **Say which numbers were measured and which were worked out from them.** The server's table of
  settings covers five sizes of machine, and says that only one was tested. ([S#24])

**Avoid**
- **A cache without a designed key, size limit and failure rule.** All three went wrong: a key too
  coarse and one too wide, everything thrown away at the limit, and an empty picture kept as valid.
  In the shop backend the stored answers never expire. When Redis is slow once, the backend does
  without it for 30 seconds, and a change made in that time doesn't remove the old answers. They
  then come back and stay until the next change. *Precaution.* **Still happening (B).** ([D#26],
  [D#28], [D#32], [B#32], [B#48])
- **Cache keys listed by hand.** A new field was forgotten one pull request after the rule was
  written. Compare the whole structure. ([D#9], [D#11], [D#26])
- **An event handler that triggers its own event.** It kept a processor core busy in every open
  dialog, and no test or screenshot showed it. Count events while the app is idle. In the web
  client, a clock that wrote the same text four times a second made the tutorial place itself again
  each time. ([D@af445ba], [W#86])
- **Measuring only one kind of visitor, with test data that is too small.** The shop frontend's
  measurements all used a phone and tiny pictures, and went from 26 to 94 out of 100. On a computer
  every tile of the shop still loads the photo as it was uploaded, which may be up to 15 MB. Measure
  both, with real pictures. **Still happening (F).** ([F@9eb16b0], [F@80a926c], [F#50], [F#54])

## Randomness and measurements

For computer players, simulations and anything else that gives another result each time.

**Do**
- **Give everything random a seed, and say what the seed covers.** The engine's first comment
  promised a game that can be repeated, but the seed reached only the shuffle and not the players.
  The terminal client first did it with a patch that it threw away, and needed it again for the next
  step. Now it is an option of the program. ([E#5], [T#7])
- **Give each user of random numbers a seed of its own.** The seed of a game shuffled the deck, and
  the first computer player got the same one. It then drew the very numbers that had dealt the
  cards. ([T#39], [T#51])
- **Build the measuring tool before the fixes it has to judge.** The engine's plays the same games
  for every version, and stores each result with the commit, the compiler and all settings. Its
  earlier numbers came from throwaway programs, and nobody can repeat those. ([E#82], [E#49],
  [E#61])
- **Agree what result you will accept before you measure.** Ideas that looked right were then
  dropped without an argument, three of four in one round. ([E#23], [E#26], [E#98])
- **Compare the same games, and give the margin of error.** In 15 games a change seemed to cost 4
  points. In 6,250 it gained 1.9. ([E#84])
- **Drop a change that measures worse, even when it is right.** Two correct fixes made the engine's
  computer player weaker. In one case two faults had been cancelling each other out. Write down what
  you tried, or somebody tries it again. ([E#66], [E#86], [E#93])
- **Judge single decisions too, not only the final score.** Sixty-six situations, with labels
  checked by a person, showed foolish choices that the average had hidden. ([E#81], [E#82])
- **Test only clear cases.** A result close to a tie changes with another compiler or seed. One such
  test noticed its fault with one seed in twelve, and was thrown away. ([E#34], [E#91], [E#94])
- **Finish the review before the long measurement.** Twice the review changed the code, and a
  measurement of more than an hour had to start again. ([E#92], [E#98], [E#99])

## Interface design

**Do**
- **Agree on a mock-up first, try its worst cases, then plan from its source.** "The mock-up wins"
  turned every wrong number in the plan into a small text fix and not a visual bug. ([D#25], [D#28],
  [D#33], [H#1])
- **List what the mock-up leaves out.** It showed one window size and the happy case. Small windows,
  long names, negative scores and end states were all decided later. The Android mock-up lists what
  it doesn't draw, and the round that breaks it isn't on the list. The new mock-up of the shop's
  Android app is drawn for one size of phone, 390 × 844, and its plan names no smaller one. ([D#34],
  [W#49], [W#50], [A#1], [M@3ca70a3])
- **Draw every screen with the most it will ever have to hold.** The Android mock-up shows the bids
  in a round of seven cards, where they just fit. In a round of eight they take a second row. On
  common phones (780 × 360 to 915 × 412) they then cover every opponent at a table of four or five.
  The check for overlaps ran at five window sizes with two to six players, and never with eight
  cards. The web client built that layout, and players had it for a month. ([A#1], [W#11], [W#79])
- **Ask before departing from an approved design,** even when a test or a size limit forces a
  change. An agent moved one approved row to save height, and the owner wanted it back. (Working
  notes, 6 December 2026.) The website numbers every agreed difference, 25 so far, so its report can
  tell a decision from a mistake. ([H#1], [H@4b15807])
- **Give text a minimum size and let decoration shrink first.** The web client drew everything at
  one scale, and laptop users complained: the text was 8 to 12 pixels high. ([D#176], [W#49],
  [W#71])
- **Size a panel for the widest text it can ever show.** Try every value: in this font 0 and 4 were
  wider than 8. Look also for text that changes while the panel is open, such as a countdown.
  ([D#34], [W#54])
- **Give every state a way out.** Check the end of a game, an error and a cancelled dialog. Give
  every notice a visible close button. ([D#17], [W#77])
- **Keep what the user entered while a control passes through other values.** Dragging a slider from
  5 to 1 and back threw away the names of four opponents. ([W#61])
- **Show a hint only when you know that it is true.** The game said "you must follow hearts" to a
  player who had none and had to play a trump. It had judged by the number of playable cards, and
  two rules can give the same number. ([T#25], [T#31])
- **Say what isn't allowed before the user tries it.** The last player to bid may not choose one
  number, and the terminal client names it in the question. ([T#3])
- **When you fix the look of something, find out first why it is as it is.** A sign for consumer
  rights was stretched in the shop frontend, so a pull request gave it its natural size. The law
  asks for exactly 250 × 50 pixels, and an older commit said so. Write such a reason beside the
  number. ([F#48], [F#52], [F@c774769])

**Avoid**
- **Polishing before the owner has seen a rough version.** Panels moved twice in one pull request,
  and a label shipped in one release was changed in the next, twelve hours later. In the web client
  a stop-gap of 1,919 lines was removed the day after the owner saw it. The Android mock-up was
  drawn with four layouts. On its third day the owner chose to play sideways only, and two were
  left. **Still happening (D).** ([D#176], [D#178], [D#185], [D#187], [W#8], [A@7974274])
- **Building an exact copy of a design nobody has tried.** The first phone table matched another
  app's mock-up to the last digit. A month later it was replaced and 20,820 lines went, because the
  bids covered other players in the longest rounds. The mock-up itself had that fault. ([W#11],
  [W#18], [W#79], [A#1])
- **A mock-up that grows into a program.** The Android one has 2,638 lines of script. Two of its
  three reviews repaired the timers behind its pause button, in code that the plan lists as not for
  the app. Decide what the mock-up has to prove, and stop there. The shop's Android app had three
  mock-ups written as real apps, 6,764 lines of Kotlin together. None was merged, and 13 months
  later drawn screens replaced them. ([A@8f1e990], [A@5cd52fa], [A#2], [M@14939b1], [M@d9d158d],
  [M@be2240d])
- **Testing a layout without its short-lived elements.** Every size was tested, but not the speech
  bubble that shows for 1.6 seconds. One banner in the web client needed four follow-ups. ([D#197],
  [W#15], [W#77])
- **Disabling a button for a reason the user cannot see.** The web client had it three times in one
  day. The worst button looked normal: the server's refusal was below the edge of the screen.
  ([D#178], [W#63], [W#65])
- **Accepting any mouse button or a held key as a decision.** Both played a card nobody chose. In
  the web client a bid appeared where Continue had just been, so a double click could make it. New
  buttons now ignore the first 0.4 seconds. A second Enter can still bid. **Still happening (W).**
  ([D#36], [D#42], [W#69], [W#78], [W#82])

## Accessibility

**Do**
- **When you hide, move or replace something, decide where the keyboard goes next.** This went wrong
  at least six times in the desktop client: a key press then opened a dialog or left the game. Use
  one function for it everywhere. The web client had it five times more, and one is open. **Still
  happening (W).** ([D#35], [D#36], [D#37], [D#42], [W#23], [W#24], [W#57])
- **Keep Tab inside an open dialog, together with whatever is shown over it.** A question with 30
  seconds to answer stood outside the dialog, out of the keyboard's reach. Cover the page at every
  size, and include links and lists in the round. ([D#35], [W#13], [W#27])
- **Test contrast with numbers.** A colour chosen for shapes came out at 2.0:1 as text, and the new
  test found two older failures. axe can't judge text over a picture or a gradient. It lists it as
  "incomplete", so count that as a failure and measure the pixels that are drawn. In the website
  that showed headings at 2.2:1 where 3:1 is needed, and a number at 4.43:1 where 4.5:1 is. The shop
  frontend's main button, white on amber, had 2.1:1. The first designs of the shop's Android app
  took over the same two colours. The new ones have a darker orange with 4.6:1, but the plan
  measures contrast only in its last phase. ([D#16], [H#3], [H#7], [F#48], [M@e8790fc], [M@3ca70a3])
- **Never let colour be the only sign.** Add a word, a mark or a movement.
  ([decision](https://github.com/conectionist/romanian_whist_desktop/blob/master/docs/DECISIONS.md))
- **Offer "no animation" with the first animation.** It also makes tests and screenshots simpler.
  ([D#38])
- **Compare what a screen reader says with what the screen shows.** It gave the wrong score, said
  "You wins", and at first never said whose turn it was. ([W#8], [W#84], [W#85])
- **Keep ticking numbers out of what is read aloud, and say the time once in words.** The shop
  frontend speaks only about what the customer did just now, such as putting something in the cart.
  ([W#26], [F#48])

**Avoid**
- **Finding keyboard problems in review every time.** In the desktop client four interface changes
  in a row missed Tab order, Enter or scrolling. Make it a test for each new screen. The website has
  one: it goes through every page with Tab, and back. **Still happening (D, W).** ([D#178], [D#179],
  [D#184], [D#185], [W#57], [W#78], [H#12])
- **Drawing your own controls without counting the cost.** A screen reader cannot read the text in
  them. **Still happening (D).** ([D#12], [D#161])
- **Saying that screen readers work without trying one.** Neither the desktop client's history nor
  the web client's records a single try. The web client's issue for it has been open since 25
  November. The website's owner tried Orca on a computer and TalkBack on a phone, from a short
  checklist. The shop frontend reached 100 out of 100 in an automatic check, and nobody wrote down a
  try with a real one. **Still happening (D, W, F).** ([D#12], [W#29], [W#86], [H#12], [H#21])

## Translation

**Do**
- **Set up text extraction early and look at its output.** The translation file was empty for seven
  weeks and nothing warned. ([D@b6f11a3])
- **Translate whole sentences, with variants for gender and number.** Romanian needs a third plural
  form from 20 up, and adjectives that agree with the person. ([D#38], [D#40], [W#84])
- **Number the placeholders, and fill each by its number.** A translation that left one out showed
  the wrong figure. ([D@86a3f1d])
- **Choose fonts by the letters of every language.** The heading font had no ș or ț. The same goes
  for symbols: without a font of your own, each system draws them differently. ([D#38], [W#3])
- **Run layout tests in every language.** A longer Romanian line covered a panel while the English
  test passed. ([D@5c218f5], [W#8], [W#11])
- **Agree the main terms with a native speaker first, and use one word per concept.** Then let them
  read each new text beside a picture of where it appears: in the web client they changed 38 of 180.
  Then use those words in every project: the website gave up four of its own for the web client's.
  ([D#38], [D#51], [D#184], [W#8], [W#11], [W#13], [H@dd1ff9b])

**Avoid**
- **Trusting that translations are current.** In the desktop client nothing fails when a new text
  has no translation. The web client has a test of 144 lines that does, and it caught 34 missing
  texts in one import. In the website the English texts give the Romanian ones their type, so a
  missing one doesn't compile. The shop frontend was called completely translated in July 2025. Its
  messages for errors, in one shared file, are still in English on the admin's pages. **Still
  happening (D, F).** ([D#162], [W#48], [W#51], [H@d88f6a0], [F@60fb4aa])
- **Making a text while the program loads.** It is then in the default language, whatever the user
  chose. A test can forbid it. ([W#8])

## Security and user input

**Do**
- **Show user-supplied text as plain text by default.** A name with a `<b>` in it appeared in bold.
  Fixing only the reported place took three rounds; changing the default ended it. A
  [terminal](#terminal-programs) obeys text too. React does that for you, but only for what React
  draws. Text that you put together as HTML yourself, for an e-mail, a printout or a map, needs it
  done by hand. The shop frontend has one such place, and its owner knows which. **Still happening
  (F).** ([D#36], [D#42], [T#27])
- **Check values before you convert them to a smaller type, and again where they are used.** A huge
  bid wrapped round to a legal 1. ([D#5])
- **Pin every tool a release downloads, and check its checksum.** The terminal client pins its test
  library to a commit, because CI builds it in the same job as the release files. *Precaution.*
  ([D#68], [T#27])
- **Keep one list of everything you store about the user.** The About page shows it, "Forget me"
  deletes it, and a test fails on anything outside it. ([W#13])
- **Put the limits in before the address is public, and say so until then.** Three phases in a row
  ended with "must not be public before the limits", and the first deployment came after them.
  ([S#6], [S#7], [S#8], [S#18])
- **Ask for a login everywhere, and name the exceptions.** In the shop backend each address asks for
  itself. When the login came, in August 2025, two addresses that change data were forgotten. They
  have been open since. The plan ticked them off as protected, and neither the security assessment
  nor the review of the whole code noticed. **Still happening (B).** ([B@91324f8], [B@4c7e94c],
  [B#45])
- **Never store what a visitor sends when you can look it up yourself.** The shop backend took the
  price from the order. Now it takes it from the product, and logs a difference. ([B@d13dd3e],
  [B#40])
- **Check every message for what its receiver may not see.** A test notes which cards each player
  may know, and looks for any other card in every message of whole games. Two leaks made on purpose
  both failed it. The engine's copy of a game has to be told who will look at it. A card that person
  may not see isn't marked as hidden; it isn't there. ([S#5], [S#7], [S#8], [E#39], [E@9f0c486])
- **Answer "what do I risk by running this?" in a document.** The terminal client's lists every
  system function that its Linux file calls, so a reader can see that it opens no file and no
  network connection. It also says what 400 streams of random input did to a build with memory
  checkers: nothing. ([T#27])
- **Send a strict security policy, and still make every text harmless.** The policy is only the
  second lock. In a trial it stopped planted scripts in Chromium, Firefox and Safari's engine, but
  planted HTML could still send the window to another address. The shop frontend had no policy for
  its first six months, and its first one still allowed scripts inside the page. ([F@db2b8bb],
  [F@f4e9ce4], [F@924b95f])

**Avoid**
- **Leaving the free safeguards off.** The engine, the desktop client and the server have secret
  scanning, push protection and dependency updates all switched off; the web client has only the
  last one off. The terminal client has the first two off, and gets updates only for its CI actions.
  The website has the first two on, and looks for updates each month, but gets no alerts when a
  package turns out to be unsafe. The shop backend and the shop frontend have all of them off, and
  all eight are public. *Precaution.* **Still happening (D, W, S, E, T, H, B, F).** ([T#27], [H#2])
- **Describing your server's weak points in a public repository.** The server's plan says that on 18
  November its machine still accepted passwords for SSH, and the README has since named the game's
  address. Fix the weakness, and keep such notes somewhere private. The shop backend repaired the
  two worst faults of its review first, and only then published it. But the same document describes
  two gaps in the login that are still open. *Precaution.* **Still happening (S, B).** ([S#18],
  [S#30], [B#40], [B#45])
- **Sending the text of an error to the visitor.** The shop backend does it in 184 places, and a
  database error shows tables and commands. Write the details to the log, and send a plain message.
  **Still happening (B).** ([B#46])
- **Opening something "for testing" in the file that production uses.** The shop backend's API pages
  were closed in production in September 2025. A change to the login opened them again in February,
  in the same file. The line above still says that they are closed. **Still happening (B).**
  ([B@97af47d], [B@be83529])
- **Starting with the secrets of the example file.** The shop backend refuses an empty secret, but
  not the one that everybody can read in `.env.example`. *Precaution.* **Still happening (B).** ([B@26773cd])
- **Customers' names, phones and addresses in the log.** The shop backend writes all three for every
  order, into a file that is kept. The number of the order is enough. **Still happening (B).**
  ([B@b871bfd], [B@dbfdff6])

## Licensing

**Do**
- **Add a licence on the first day.** Three versions were published without one, so nobody had
  permission to use the code. The terminal client published 13 versions like that. Both of the
  shop's repositories are public and have none. If that is on purpose, say so in the README. **Still
  happening (B, F).** ([D#43], [T#17])
- **Check that your licence fits those of your dependencies, in both directions.** ([D#43], [D#45],
  [T#17], [T#18])
- **Think of servers when you choose a licence.** Under the GPL, somebody could run a closed game
  server on the engine and share nothing, because its players never receive a copy. The AGPL closes
  that gap. Versions already published keep their old licence. ([E#37])
- **Credit each picture, font and sound with its source and licence as you add it.** Working it out
  later turned up a second artist. ([D#46])
- **With the AGPL, offer users the source of the very version they use.** The server reports its
  commit, and the web client links to it. A Docker build has no git history, so the commit must be
  passed in, or it is empty. ([S#13], [S#18], [W#13])

**Avoid**
- **Packages without the licence texts.** The v2.8.0 downloads hold neither the project's own
  licence nor the framework's. The terminal client's downloads are a single program that names no
  licence. **Still happening (D, T).** ([T#17])
- **A GPL app that needs closed libraries.** The Android client is planned under the GPL, with
  Google's libraries for notifications, for scanning a code and for updating the app. All three are
  closed or bring closed parts. The GPL [doesn't allow that by
  itself](https://www.gnu.org/licenses/gpl-faq.html#GPLIncompatibleLibs): the owners of all the code
  have to add a permission. The plan doesn't mention it. *Precaution.* **Still happening (A).**
  ([A#2], [A#3])

## Working with AI agents

**Do**
- **Write the rules before the first code.** An agent copies the style it finds. In the desktop
  client, told to match the comments around it, it spread the ones that later took 20 pull requests
  to clean. It copies words too, so a rule added later doesn't undo what the files teach. A rule
  given in a review is forgotten with it: the engine's next pull request broke it again.
  ([D@5ea75df], [D#49], [W#52], [E#5], [E#7], [E#43])
- **Turn a rule into a check when you can.** A note about one compiler error did not stop it coming
  back in the next pull request. ([D#184], [D#185])
- **Take the checks to the next project, not only the rules.** The web client copied the desktop
  client's comment rules and left its scripts behind. The rules were then broken in at least four
  pull requests, and people had to find it. The server and the terminal client left them behind too.
  The engine took them over from the desktop client in two days, and only the comment check stayed
  behind. The website has the comment rule without the script too, and no formatter or linter. The
  shop backend took it over in November, and has none of the three either. The shop frontend hasn't
  even the rule. **Still happening (W, S, T, H, B, F).** ([W#3], [W#7], [W#8], [W#11], [S#18],
  [E#58], [E#70], [E#74], [T#26], [H#1], [B#47])
- **Put a rule where the next session starts.** A fix explained in one workflow file was not seen by
  the agent that wrote the next one. ([D#44], [D@126f5d4])
- **Limit what an agent may use on your computer.** Name the number of build jobs, one heavy command
  at a time, at low priority. Count image builds too: one command can build them all at once. The
  website's build sets its own limits, so nobody has to remember them. ([D@a9ac09d], [W#5], [S#13],
  [H@ae44f48])
- **Give the reviewing agent a fresh start, without the author's reasoning.** A second, uninformed
  reviewer found 6 to 14 more problems in each of five reviewed changes. One reviewer's tool read a
  plan that already held the author's account, so the server now writes that account after the
  review. ([D#90] to [D#94], [S@8d6d942], [E#92], [T#27], [H#1], [H#16])
- **Check the brief as hard as the code.** The three most serious faults in the website's release
  came from the instructions that the writing agent was given. It had followed them. ([H#16],
  [H#21])
- **Ask for what was not checked, and on which configuration.** ([D#112], [D#184])
- **Have visual work shown in pictures.** Before and after, or app and mock-up side by side.
  ([D#26])
- **Give cloud agents a working build before giving them code.** Without one, CI became the
  compiler. ([D#55], [D#56], [W#3])

**Avoid**
- **Letting an agent type into a live desktop.** The app had closed, and the keys went into another
  program on the owner's screen. Use an off-screen or nested display. ([D#15])
- **Changing build files while a background build runs.** It destroyed the build, and the empty
  result read like a pass. ([D#16])
- **Editing text in bulk by script without reading the result.** Lowering capitals also changed
  quoted words, a constant and language codes. ([D#92], [D#93])
- **Out-of-date instructions.** Agents follow them. The server corrected its own when the branch it
  named was merged. **Still happening (D).** ([D#161], [W#28], [S#29])
- **Leaving the evidence, or the tool that made it, on the agent's machine.** The before-and-after
  pictures of one large change are links to a temporary folder that no longer exists. Four scripts
  checked the Android mock-up, and none was committed. The plan wants the app's tests to be a port
  of one of them. The website puts its comparisons on a page that stays, but only its owner can open
  it. The new mock-up of the shop's Android app needs a file that isn't in the repository. It can
  only be seen on a page that its owner can open, and its README says so. **Still happening (A,
  M).** ([W#3], [A#1], [A#2], [H#4], [H#7], [M@3ca70a3])
- **Taking the agent's own report as proof.** On 3 August 2025 a document in the shop backend called
  its login "PRODUCTION READY", with every box ticked. It accepted the wrong kind of token until
  February, and two addresses had no check at all. Ask how each claim was tried, and try one
  yourself. Three months later four AI models each wrote a security assessment of the shop frontend.
  Two said that a certain kind of fault wasn't there, and it was. The project has had a rule against
  this since its first week, called "no premature celebration": test first, then tick the box. Four
  designs for the shop's Android app each have 44 ticked boxes, such as "Authentication flow", "Push
  notifications" and "Comprehensive testing". None of it was ever built. Leave a box empty until
  somebody has seen the thing work. ([B@4c7e94c], [B@c46e849], [B@91324f8], [F@e3c8562],
  [F@a8b1d13], [M@e8790fc])
- **Asking several models for the same document and keeping them all.** The shop frontend has four
  security assessments and several designs for one Android app. One file has "WINNER!!!" in its
  name, and nothing says why it won or what was done about it. Keep one, with what you took from the
  others, and turn each finding into an issue. In the app's own repository the four designs by four
  models have 13,711 lines. Copies of them are in the shop frontend too, and one of the copies now
  differs from the original. The app is to be built from yet another design. **Still happening (F,
  M).** ([F@e3c8562], [F@8f6c144], [M@e8790fc], [M@3ca70a3])

---

# Part 2: By language, tool and platform

## GitHub Actions

**Do**
- **Run on `pull_request`, and on `push` only for the main branch.** With both unfiltered, every push built
  everything twice. Group runs by pull request so a new push cancels the old run. ([D#21], [E#38],
  [T#23])
- **Set `timeout-minutes` on every job and on each step that downloads.** The default is 6 hours. **Still
  happening (S, T, B, F, M).** ([D#167], [D#172], [W#5], [E#78], [H#3])
- **Set `retention-days` on artifacts.** They filled the storage quota, and runs whose tests had passed then
  failed at the upload. The setting is still missing. The terminal client met the same limit in
  October, and has no such setting either. The website keeps them for seven days. The shop backend
  has none either. **Still happening (D, T, B).** ([D#23], [D#24], [T#17], [H#3])
- **Give an upload `if-no-files-found: error`.** On Windows the program was in another folder than on Linux, so the
  terminal client uploaded nothing there, and the job stayed green. ([T@8edbe15])
- **Archive with `tar` before uploading.** The upload step drops executable bits and turns links into
  copies. ([D#2])
- **Check path filters when you add a check.** A changelog check sat in a workflow that ignores
  Markdown files, so it would never have run. A filter also looks at the whole pull request, so a
  push of documents alone still starts a full run. To skip documents but not the README, use `paths`
  with a `!` pattern: the last pattern that matches a file decides. ([D#170], [S#9], [S#13], [E#59],
  [E#78])
- **Pin third-party actions to a commit, at least any that can write.** The desktop client, the web
  client and the server publish with actions pinned to a tag that its owner can move. The terminal
  client pins its one to a commit, and Dependabot proposes the next one each month. The website uses
  tags on purpose, to get fixes without a pull request for each. *Precaution.* **Still happening (D,
  W, S, H, B, F, M).** ([T#27], [T#28], [H#3], [M@edde2ce])
- **Use the latest released versions of GitHub Actions unless there is a good reason not to, and
  write down each exception.** Keep pinned commits or tags up to date (for example with Dependabot,
  as the terminal client does) instead of leaving old action versions in workflows. *Precaution.*
  ([T#27], [T#28])
- **Start each workflow with `permissions: contents: read`.** Give write access only to the job that publishes. In the shop
  backend every job may write packages, the one that runs the tests too. So may every job of the
  shop frontend. In the shop's Android app every job may change the repository, the one that tests a
  pull request too. **Still happening (B, F, M).** ([T#27], [H#3], [B@02807d0], [M@edde2ce])
- **Print logs with `if: ${{ !success() }}`.** `failure()` is skipped when a job runs out of time. Give the step the settings it
  needs, or it prints nothing. The server still uses `failure()`. **Still happening (S).** ([W#5], [S#18])
- **Run the job in a container of the system you mean.** Even on a runner with the right Ubuntu,
  CMake was newer than that Ubuntu's own, so the owner's version went untested. ([S#13])
- **Use one job with a matrix, not a copy for each system.** In the engine a new compiler flag had
  to go into three identical jobs. Set `fail-fast: false`, or the first failure hides whether the others fail too.
  The terminal client split its matrix into three jobs so that each shows by name, and now has most
  steps three times. A `name` with the system in it does the same for a matrix. The shop backend has
  two workflows with nearly the same steps, one started by hand. Give a single one a `workflow_dispatch` trigger
  with inputs. The shop frontend has the same two. The shop's Android app has the same preparation
  written out in five jobs of two workflows. **Still happening (T, B, F, M).** ([E#33], [T@d10c34d],
  [T#43], [B#46], [M@7056f83])

**Avoid**
- **Images ending in `-latest`.** They change under you. In the desktop client Linux is now pinned, and
  Windows and macOS are not. The web client, the server and the website still use `ubuntu-latest`, and the
  engine uses all three. The terminal client has pinned only its Linux build. **Still happening (D,
  W, S, E, T, H, B, F, M).** ([D#44], [D#62], [S#13], [T#34], [H#3])
- **`cancel-in-progress` on the main branch.** Merges close together cancel each other, so 22 commits on the desktop
  client's have no finished run. Switching it off helps, but a newer push still replaces a run that
  waits. `queue: max` in the group [keeps up to 100
  waiting](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency),
  as long as `cancel-in-progress` isn't true. The website uses it for publishing. **Still happening (D).** ([D#21],
  [W#5], [H#16])
- **Making everything wait for a macOS runner.** GitHub supplied the desktop client with none within
  15 minutes 29 times, 28 of them since 30 November, and its releases wait for that job too. The
  engine was left without one 25 times, 24 of them since 15 December. Retry automatically, or keep
  it out of what blocks other platforms. The terminal client was left without one 8 times since 23
  November. It now requires that build, so a missing machine holds up the merge too. **Still
  happening (D, E, T).** ([D#89], [D#201], [E@77d0af5], [T#40], [T#56])
- **Files with the same name in two artifacts.** `merge-multiple` puts them in one folder, and one overwrites the
  other without a word. Put the system in the name. ([T@44da14a])
- **Auto-merge without required checks.** `gh pr merge --auto` waits only for checks that are required. With none, it
  merged at once, before any build had finished. ([T#49], [T#50])
- **Counting on the time of a scheduled run.** The website's is due at 03:17 UTC, and on each of its
  16 days GitHub started it 6 to 20 hours late. GitHub [says that runs can be late or
  dropped](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
  when it is busy. In a public repository it also [switches schedules
  off](https://docs.github.com/actions/managing-workflow-runs/disabling-and-enabling-a-workflow)
  after 60 days without activity. ([H#16], [H#21])
- **A branch filter that leaves out stacked pull requests.** With `pull_request: branches: [master]`, a pull request into any other
  branch starts nothing. Five of the shop frontend's went into a branch that collected them, and
  none had a CI run of its own. A page with no checks looks almost like a page with green ones.
  Leave the filter out. **Still happening (F).** ([F#49], [F#53])

**Small traps**
- `! grep …` never stops a step, although the step runs with `bash -e`. Write an `if` with a message.
  ([H@7ad3338])
- A step's `env` can't change `GITHUB_STEP_SUMMARY`. Set it in front of the command. ([H@50b5c31])
- Dependabot and scheduled workflows are read only from the default branch. Dependabot can still aim
  its pull requests at another one, with `target-branch`. ([H#2], [H#20])
- In a pull request `github.ref_name` is something like `30/merge`, which can't be the tag of a Docker image.
  ([B@ae30312])
- `type=sha,prefix={{branch}}-` makes a tag that begins with a dash in a pull request, because there is no branch name there.
  Docker refuses it. ([F@c78e910])
- A secret that doesn't exist is an empty text, and no step fails. The shop's Android app decodes
  its signing key from one. Without it the key is an empty file and the step is green. Check with
  `test -s`. ([M@edde2ce])

## C++

**Do**
- **Turn on warnings as errors from the first file, for your own code only.** Treat third-party
  headers as system headers. The engine had none in its first month. Switching them on found a loop
  whose results nobody used, and code that relied on a warning that was off. The terminal client had
  none in its first three months. ([D#83], [E#32], [T#33])
- **Use the warnings of your strictest compiler on every machine.** Windows rejects a local variable
  that hides a member, and GCC says nothing unless you add `-Wshadow`. It failed three pull requests in
  eight days, and the flag is still missing. Add `-Wconversion` for narrowing. The server has had `-Wshadow` since its
  first source file, and the engine since September. **Still happening (D).** ([D#176], [D#184],
  [D#185], [S#2], [T#33])
- **Build the optimised configuration before a pull request.** Some GCC warnings appear only there.
  Others appear only without optimisation, so the engine's CI builds both. ([D#83], [D#184], [S#5],
  [E#33])
- **Run address and undefined-behaviour sanitizers in CI, and the thread sanitizer for threaded
  code.** The first two caught a leak the day after they were added. The third is still run by hand.
  The server runs all three by hand only, and its 1.0.0, with all the new code for stopping, had no
  run with the thread sanitizer. The engine's CI has run the first two since 15 December. The
  terminal client ran those two once, by hand. **Still happening (D, S, T).** ([D#84], [D#54],
  [D#157], [S#18], [S#29], [E#51], [E#58], [T#27])
- **Check that a sanitizer build really has the sanitizer.** The documented command ran a normal
  binary and looked like a pass. In the server, the undefined-behaviour sanitizer reported a fault
  and let the test pass, until `-fno-sanitize-recover` was set. `-fno-sanitize-recover=all` covers every check. Add `float-cast-overflow` and `-D_GLIBCXX_ASSERTIONS`, which the usual
  flags leave out. ([D#7], [S#2], [E#58])
- **Add `.clang-format` with the first file.** Added late, it changed 132 files in the desktop client and 87 in
  the engine. The server and the terminal client have neither it nor a linter. **Still happening (S,
  T).** ([D#116], [E#70], [T#32])
- **Bring in clang-tidy family by family.** 1,296 hits became zero in two days: small ones fixed at
  once, others switched off with a reason or parked in a list that shrank to nothing. The engine's
  190 took less than a day, with the desktop client's settings. ([D#119], [D#128], [E#74], [E#75],
  [E#76])
- **Read what a linter check skips.** One skipped more functions than it reported: 102 against 81.
  ([D#120])
- **Let the compiler guard your lists.** Use a defaulted `==`, a `switch` without `default`, and `static_assert` beside text
  that depends on a value. The `switch` needs `-Wswitch`, which is part of `-Wall`. Mark functions that only answer
  a question `[[nodiscard]]`. ([D#26], [D#29], [D#111], [E#32], [E#76], [T#15], [T#38])
- **Choose the language standard by your oldest compiler.** Building on an old Linux for
  compatibility also means its compiler. ([D#149])
- **Declare a thread after everything it uses.** Members are destroyed in reverse order, so a `std::jthread`
  declared last is joined first.
  ([rules](https://github.com/conectionist/romanian_whist_server/blob/master/docs/server-plan.md#45-lifetimes-and-declaration-order),
  [S#5])
- **Only set a flag in a signal handler.** The server's network library wrote to its log there,
  which isn't safe. Now a timer sees the flag and does the rest. In a program without threads or a
  log, `write` and `_exit` are safe there too. ([S#2], [T@52f227e])
- **Expect decimals to differ between systems.** For Apple's own processors the compiler joins a
  multiplication and an addition into one step, which rounds differently, and a computer player
  chose another card. `-ffp-contract=off` stops that. Functions such as `std::exp` still differ, so compare exact results
  on one system only, and test an order or a margin everywhere else. ([E#19], [E#23], [E#26],
  [T#34])
- **Write your own shuffle if a seed must give the same result everywhere.** `std::mt19937` gives the same
  numbers on every system. `std::shuffle` and the standard distributions don't. Use `std::stable_sort` where the order of ties
  matters. ([E#5], [E#75])
- **In a library, use one namespace, and start every include guard with the library's name.**
  Twenty-four headers of the engine had guards such as `CARD_H`. A client with a guard of the same name
  silently loses one of the two headers, and one new guard was already taken by a client. ([E#69],
  [E@c5c06d6])

**Avoid**
- **Checks that exist only in debug builds.** An assert on a function's preconditions does nothing
  in a release. The engine throws an exception, which a release does too. **Still happening (D).**
  ([D#159], [E#5], [E#7])
- **`M_PI` and other extensions.** Windows doesn't define it. Use `std::numbers::pi`. ([D#18])
- **Signalling a condition variable after unlocking, if the waiter may destroy it.** ([D#6])
- **Pointers into a container that is filled again.** The engine's finished rounds pointed into the
  one deck, which is shuffled again for each round, so they all showed the wrong cards. Copy small
  values. ([E#10])

**Small traps**
- `strtol` and `strtoull` skip leading spaces and accept a sign, so " +7" was read as 7. Check that the first
  character is a digit. ([T#46], [T#47])
- `std::tolower` changes only A to Z until the program sets a locale. ([T#41])

## CMake

**Do**
- **Put everything but `main()` in a library.** The tests then link the real code. ([D#1], [T#9])
- **Keep presets for debug, release, a second compiler and the sanitizers.** Give each purpose a
  folder of its own. An option switched off once stays off in its folder: with the tests off, ctest
  finds none and passes. ([D#6], [D#7], [E#74])
- **Check the number of tests, not only the colour.** An old build folder ran 42 tests while another
  ran 46, and both were green. Pass `--no-tests=error` too. With Visual Studio, name the `configuration` in the test preset
  too, or no test is found. ([D#6], [D#27], [E#5], [T#9])
- **Set a `TIMEOUT` on tests.** With only `enable_testing()`, ctest's limit is 10,000,000 seconds. The server has none.
  The engine sets one only for the tests with sanitizers, and the terminal client for a single test.
  **Still happening (S, E, T).** ([D#153], [E#58], [T#34])
- **Stop with an instruction when a submodule is missing.** Otherwise the build fails later with
  errors that never mention it. ([D@dfed5ee0], [T@61525a3])
- **Warn when a tool falls back in silence, and check the result.** ([D#65])
- **Keep your warnings and tests out of other people's builds.** Switch them on only when yours is
  the main project (`PROJECT_IS_TOP_LEVEL`), and make the flags `PRIVATE`. ([E#5], [E#32], [T#33])
- **Declare your pinned version of a library before you add another project.** With `FetchContent` the first
  declaration of a name wins, so the engine's looser one could replace the terminal client's.
  ([T#27])

**Avoid**
- **`--parallel` or `-j` without a number.** For Makefiles it means no limit. ([D#19], [D#44])
- **Assuming embedded resources are embedded.** Three ways of listing them built cleanly and
  embedded nothing. Test one at run time. ([D#1], [D#9])
- **Escaped variables inside a macro's text.** They are filled in too early, while still empty. That
  is how a clean-up step deleted nothing. ([D#60])

**Small traps**
- Visual Studio puts programs in a `Release` folder. Set `RUNTIME_OUTPUT_DIRECTORY_RELEASE` to have the same path everywhere.
  ([T@8edbe15])
- A library that you fetch is built with the compiler's default C++ standard, not yours. Catch2 then
  had no way to print a `string_view`, and the tests didn't link on Windows and macOS. ([T#27])
- A test name can't begin with `--`, because the test program takes it for an option. ([T#9])

## Qt

**Do**
- **Run tests with a full `QApplication` on the `offscreen` platform.** But its windows are never active, so check
  focus in the real app too. ([D#9], [D#11], [D#37])
- **Give every `QTimer::singleShot` an owner.** Without one, it fires in the next test. ([D#132])
- **Clear queued events from a finished session.** Qt removes them when the receiver goes, not when
  the sender does: 618 old updates arrived in the next game. ([D#6], [D#17])
- **Carry the screen's pixel ratio through every drawing function.** Missing it blurred pictures in
  three pull requests in a row. ([D#9], [D#11], [D#12])
- **Point `lupdate` at the library that holds the texts.** It read only `main.cpp`, and the file stayed empty.
  ([D@b6f11a3])
- **Set `Qt::PlainText` on labels.** They guess, and treat a name with tags as rich text. ([D#36])
- **Pin the test font.** Adding a font changed the default for the whole test suite on Windows.
  ([D#26])
- **Ship only the plugins you use, and test that version.** Pictures that were JPEG files named `.png`
  worked in development and would have been blank in the release. ([D#2], [D#40])

**Avoid**
- **`exec()` on a dialog while a worker waits, or when the window must stay closable.** The window's
  close button stopped working. Use a panel inside the window. ([D#14], [D#17])
- **Replacing a native control lightly.** A hand-made menu bar took 1,618 lines and three rounds of
  fixes, and lost its screen-reader role. ([D#54], [D#161])
- **Expecting what is drawn on top to be clicked first.** In a graphics scene, an item that ignores
  the mouse passes the click to what it covers. ([D#27], [D#34])

**Small traps**
- `connect()` adds a connection each time, so a second call runs the handler twice. ([D#6])
- `%n` plurals need a loaded translation, in English too. ([D#12], [D#17])
- `elidedText()` returns a single letter unchanged, so a "shorten until it fits" loop may never end. ([D#154])
- Two shortcuts on the same key cancel each other, and `&` in a button's text makes one.
  ([D@6924bf9])
- `slots` is a macro, so a variable with that name disappears. ([D#15])
- `setAlignment(Qt::AlignHCenter)` also drops the vertical centring. ([D#178])
- On Linux, set `OpenGL_GL_PREFERENCE` to `LEGACY`, or the program may need a library that many desktops lack. ([D#65])

## Drogon (C++ web framework)

**Do**
- **Set the list of file types yourself.** Its own list has neither WebP nor JSON, so the cards and
  portraits were not found. It also serves folders whose name starts with a dot, unless you refuse
  them. ([S#11], [S#12], [S#18])
- **Turn off its signal handling and use your own.** ([S#2])
- **Join every thread that can send before you call `quit()`.** A message sent after that reads freed
  memory. ([S#2])
- **Count connections per visitor yourself.** Behind a proxy, its own limit sees only the proxy.
  ([S#18])
- **Turn off `sendfile` if files can change while the server runs.** It fixed the length of a file over 200
  KB and kept it for five seconds, so a longer new version arrived cut short. ([S#13], [S#18])
- **Remove the `Server` header and the default 404 page.** Both give its name and version. ([S#18])

**Small traps**
- Port 0 gives each of its threads another port, and a host name in place of an address ends the
  program. ([S#2])
- From another thread only `send()` is safe. Even asking whether a connection is closed is a data race.
  ([S#2])
- It reads only the first `X-Forwarded-For` line, so your proxy must send exactly one. ([S#18])
- Its answers to malformed requests (400, 405 and 413) carry none of your headers. ([S#18])
- A message over the size limit ends the connection without a reason, and a browser sees code 1006.
  ([S#2])
- It makes an upload folder at the start, and writes larger request bodies there. Cap their size.
  ([S#2])

## Linux

**Do**
- **Build on the oldest distribution you support.** A binary needs a glibc at least as new as the
  build machine's, and glibc cannot be shipped with it. The terminal client's download needs Ubuntu
  24.04. **Still happening (T).** ([D#57], [D#62], [T#55])
- **Run `ldd` on everything in the package, on a clean image, before installing test tools.** Their
  dependencies could hide a missing library. ([D#62])
- **Find out which file needs a library before you ship that library.** `readelf -d` shows it. ([D#65])
- **Ship `libxcb-cursor` with a Qt app.** A stock Ubuntu desktop doesn't have it. ([D#62])
- **Plan for the day your build image is retired.** GitHub retires Ubuntu 22.04 on 17 April 2027,
  with planned failures before that. ([D#149])
- **Test an AppImage with `--appimage-extract-and-run`.** Containers have no FUSE, and some users don't either. ([D#68])
- **Set the app name, desktop file name and window icon in code.** Otherwise an AppImage shows a
  generic icon. ([D#68])

## Windows

**Do**
- **Ship the Visual C++ runtime beside the program, and check for each DLL in CI.** The deploy tool
  only warns when it cannot find it. The terminal client's `.exe` needs that runtime too, and neither
  brings nor mentions it. A single file can have it linked in with `/MT`. **Still happening (T).**
  ([D#47], [T@0910fc1])
- **Check what the deploy tool added.** It copied a Windows system file that can stop the app on
  older versions. ([D#48], [D#60])
- **Compile with `/MP`.** With parallel jobs, a build went from 548 to 94 seconds. ([D#19])
- **Check that the icon is inside the `.exe`.** ([D#174])
- **Keep test names in plain ASCII.** `ctest` hands each name back to the test program. On Windows a `§`
  arrived as something else, and three tests were not found. ([E#20])

**Avoid**
- **Shipping without starting the packaged app.** CI only checks the list of files. The terminal
  client's CI runs the unit tests there, but never the program. **Still happening (D, T).**
  ([T@0910fc1])

**Small traps**
- `windows.h` turns `min` and `max` into macros, and `std::min` no longer compiles. Define `NOMINMAX` before you include it.
  ([T@554f294])
- With `/W4 /WX`, the standard `getenv` stops the build. Define `_CRT_SECURE_NO_WARNINGS`. ([T#33])
- `SetConsoleOutputCP(CP_UTF8)` changes only what the console shows. Accented letters that somebody types still arrive in the
  old code page. ([T#27])

## macOS

**Do**
- **Decide on signing before you offer a download.** Without it, a downloaded app is reported as
  "damaged". At least sign it ad hoc, and put the workaround beside the download. The terminal
  client's file isn't signed either. **Still happening (D, T).** ([D#59], [T#27])
- **Set the oldest macOS version and the processor types yourself.** Otherwise the build targets the
  build machine: here, only Apple Silicon with macOS 26 or later. The terminal client's file has the
  same limits. **Still happening (D, T).** ([D#64], [T#55])
- **Look at the app on a real Mac.** Tests draw another style, so nobody knows whether the largest
  dialog fits there. **Still happening (D).** ([D#180])

**Avoid**
- **Assuming fonts and focus behave as on Linux.** The same font gave lines 3 pixels taller, and in
  the tests closing a menu left no active window. ([D#54], [D#179])

## Desktop apps

**Do**
- **Save settings, language and window position from the first version.** The desktop client asks
  for the language at every start. **Still happening (D).** ([D#98])
- **Choose the minimum window size after display scaling.** A Full HD screen at 150% gives an app
  only 1280×720, which is below the desktop client's minimum. **Still happening (D).** ([D#176])
- **Warn about an unknown command-line option, and start anyway.** ([D#39])
- **Use the system clock for time that must include sleep.** A steady clock can stand still while a
  laptop sleeps. ([D#195])

## Terminal programs

**Do**
- **Decide once, at the start, what the terminal can do.** Output to a file, `NO_COLOR`, `TERM=dumb` and a language
  setting without UTF-8 each take something away, and the user's options win over all of them. No
  other code asks again. ([T@5a9e9b0], [T#24])
- **Put the terminal back however the program ends.** Ctrl+C left the shell on the game's screen,
  without a cursor. A destructor covers errors, and a signal handler covers Ctrl+C. ([T@52f227e])
- **Take the whole line with every answer.** The number was read and its Enter left behind. The next
  "Press Enter" took that one, and never waited. ([T#19], [T#21])
- **Treat the end of the input as "quit".** Ctrl+D, or a file that ran out, sent the game into
  endless output. ([T@350a333])
- **Ask for a key only when the program waits for one.** The game did it 122 times in a log file.
  Let the text and the pause ask the same function. ([T#35], [T#49])
- **Check names and options before you print them.** A terminal obeys the escape codes in a text, so
  a name could recolour the screen or rename the window. Which bytes are dangerous depends on the
  terminal's encoding. ([T#27])
- **Name the option when its value is wrong.** `--seed=-1` was answered with "unrecognised option", which
  sent the user to a help text that lists it. A bad value in an environment variable is still
  ignored without a word. **Still happening (T).** ([T#46], [T#47], [T#48])
- **Write each frame in one go, and move the cursor home rather than clear the screen.** It then
  neither tears nor flickers. ([T@b9403cb], [T#24])
- **Let one command play a whole run into a text file.** With a seed and no waiting, the same run
  gives the same file, so a change to the screen can be read as a diff. ([T#7], [T#34])
- **Try each change in a pseudo-terminal.** `script` gives you one. A pipe changes what the program does,
  so some faults show only there. ([T#21], [T#49])

**Avoid**
- **Asking for the window's size more than once per frame.** A resize in between can mix two
  layouts. *Precaution.* **Still happening (T).** ([T#37])

**Small traps**
- On Linux, `std::cin.rdbuf()->in_avail()` is always 0, so it can't tell you whether input is waiting. ([T#19])
- A failed `std::cin >> value` at the end of the input leaves `value` as it was. Give it a value first. ([T@350a333])

## Web apps

**Do**
- **Ask again for a picture that failed.** A browser never does, so one lost request leaves a hole
  until a reload. Background pictures and fonts have the same weakness. ([W#43], [W#45])
- **Give a stalled request a deadline.** It raises no error, and the browser shares it among all
  elements with the same address, so all of them must let go of it. ([W#45])
- **Take layout limits from the browser's window, not from the screen.** A 1366 × 768 laptop leaves
  about 1366 × 650. That fell just under the limit, so an ordinary laptop kept text 9 pixels high.
  ([W#71], [W#72])
- **Give each CSS class one owner.** A portrait button named `.face` restyled every playing card. The
  test page didn't load that style sheet, so no picture showed it. ([W#7])
- **Decide what Back does, and change the address once per move.** It was pushed at every redraw, so
  Back could never leave a table. ([W#7])
- **Leave keys with Alt, Ctrl or Shift to the browser.** Tabs that moved on Left also took Alt+Left.
  ([W#57])
- **Reset a panel's scroll each time you show it, and focus with `preventScroll`.** It opened in the wrong place
  four times. ([W#8], [W#11])
- **Tell other tabs with a signal of its own.** "Forget me" deleted the token, and a second tab
  wrote it back. ([W#13])
- **Set line heights yourself when a layout must match something.** The browser rounds the default
  ones to whole pixels. ([W#3])
- **Send each visitor only the code that they need.** For more than a year every customer of the
  shop also loaded the admin's pages and the libraries for PDF and Excel files: 1,157 KB, packed.
  Loading each page when it is opened made it 126 KB, and the score for speed on a phone went from
  25 to 95. Set a limit in CI, or it grows back. ([F#49])
- **Plan for a part of the program that doesn't arrive.** When pages load one by one, an old tab
  asks for files that a new version has replaced. Try once more, then reload the page, but only once
  and never while offline. The shop frontend's first guard against endless reloads lasted ten
  seconds, so a slower failure could go round for ever. ([F#49], [F#52])
- **While data loads, draw the real frame, not a simpler one.** The shop frontend's header grew when
  the data came, and pushed everything below it down by 206 pixels, just as people went to tap.
  ([F#49], [F#53])
- **Load at once the pictures that show first, and the others when they are needed.** `loading="lazy"` on
  everything holds back the largest picture on the screen. Give a high priority to one picture only.
  ([F#54])
- **Tell search engines what the page shows, from the same source.** The shop frontend told Google
  that everything was in stock, also when a list had ended. ([F#47])

**Avoid**
- **Testing in Chromium only.** Eleven of the web client's last 17 pull requests say that Safari,
  Firefox or real devices were not tried. Version 2.0.0 has an iPhone-only button that nobody has
  seen on an iPhone. Playwright runs all three engines. The website tried Firefox and Safari's
  engine once, by hand, and Firefox showed two faults that Chromium had hidden. Its CI still runs
  only Chromium. The shop frontend's 848 tests run in a made-up browser (jsdom), and CI never opens
  a real one. **Still happening (W, H, F).** ([W#62], [W#79], [H#12], [H#21], [F#54])
- **Widths in `srcset` that the pictures don't have.** The browser chooses by the widths that you name.
  The shop frontend named 300, 600 and 1200 pixels, and the backend makes 200, 800 and the original.
  Phones took files that were too large. Four guesses at `sizes` didn't help, and then the page chose by
  the browser's name, which gives every computer the original. Take the widths from whoever makes
  the pictures, and read `currentSrc` in a real browser to see what was loaded. **Still happening (F).**
  ([F@4f05e7f], [F@9eb16b0], [F@80a926c])
- **A nonce that is the same for everybody.** It has to be new in each answer. The shop frontend
  made one when its container started, so anybody could read it in the page. A page that is served
  as a file can't do better: move the scripts into files, and allow only those. ([F@f4e9ce4],
  [F@924b95f])

**Small traps**
- `body.focus()` does nothing, so a hidden field keeps the keyboard. Take it off with `blur()`. ([W#23])
- Moving an element within the document drops its focus. ([W#57])
- `overflow: hidden` can still scroll when something inside gets the focus. `overflow: clip` can't. ([W#72])
- `button { pointer-events: auto }` wins over a parent that switched them off. ([W#79])
- `[tabindex]:not([tabindex="-1"])` in a list of selectors doesn't stop `button` from matching one with `-1`. ([W#57])
- `scrollWidth > clientWidth` compares whole pixels, so a text cut by a fraction isn't noticed. ([W#55])
- `Number("")` is 0, so an emptied field asked for the minimum. ([W#7])
- Text in flex items is copied as separate lines. ([W#56])
- A `<dialog>` gives the focus back as it closes, but its `close` event comes a moment later. By then the
  visitor may have opened it again. ([H@d4a3adc], [H@c8313b5])
- After a new `src`, the old picture stays on show until the new one has come. In Firefox `decode()` answers
  for the old one. ([H@c8313b5], [H@5f4c12f])
- A box centred with flex that doesn't fit is cut off at the top, where nobody can scroll. `margin: auto` on
  the box centres it too, and gives way. ([H@73f1cf9])
- An `IntersectionObserver` can hand over several changes at once, the oldest first. Read the last. ([H@75719f8])
- Firefox keeps a `<video>` in the Tab order after you remove its controls. ([H@dda8590])
- A list without markers [may no longer count as a
  list](https://www.scottohara.me/blog/2019/01/12/lists-and-safari.html) for a screen reader in
  Safari. `role="list"` brings it back. The website has added it, and nobody has tried it there. ([H@88e9d16])
- A page drawn in the browser answers 200 even when the product doesn't exist. Put `noindex` on what it
  shows then. The shop frontend says `index` there. **Still happening (F).** ([F@bb7ef02])

## React

**Do**
- **Give everything that stays on the page a `key`, in its loading state too.** Without one React uses
  an element again for something else. In the shop frontend the placeholder of a list became the
  header, and the browser counted a jump of 473 pixels. Keys took the measure of such jumps from
  0.578 to 0. ([F#53])
- **Load each page with `lazy`, and keep one `Suspense` around the place where pages appear.** The old page
  then stays until the next one is ready. Fetch what is likely to come next while the browser is
  idle. ([F#49])
- **Clear what the visitor entered only after the next page shows.** The shop frontend emptied the
  basket after an order, while the page that confirms it was still loading. On a slow connection the
  customer would have read "your cart is empty". A review found it before the release. ([F#52])
- **Put what comes from the server into one store, and empty it when somebody logs out.** The shop
  frontend uses TanStack Query for it. Remember the [service
  worker](#service-workers-and-installed-web-apps), which has a store of its own. ([F@1e5a73e])

**Avoid**
- **Building a second version of a page beside the first.** The shop frontend made its lists into
  tabs, and kept the old pages. Each change to one has to be made in the other too. **Still
  happening (F).** ([F@7bdb4df])

**Small traps**
- React makes only its own text harmless. HTML that you build by hand is [yours to
  check](#security-and-user-input), `dangerouslySetInnerHTML` included.
- An error boundary keeps showing its message on the next page unless you reset it when the address
  changes. ([F#49], [F#52])
- `react-markdown` draws tables only with the `remark-gfm` plugin. ([F#41])

## Service workers and installed web apps

**Do**
- **List what may be kept, and keep nothing else.** The shop frontend's service worker keeps every
  answer to a `GET` for an hour or longer, except those about logins. So the admin's lists of orders,
  with names, phones and addresses, stay in the browser after logging out. Never keep an answer that
  needs a login. *Precaution.* **Still happening (F).** ([F@ccb62eb])
- **Switch notifications off when somebody logs out.** The browser's subscription doesn't end with
  the login, so a logged-out device still showed the admin's messages about orders. ([F@5acd459])
- **Start the service worker after the page has loaded, and leave large files that few people need
  out of its first download.** That made it 1.19 MB in place of 3.58. ([F#49])

**Avoid**
- **Keeping a change that you took back without writing down why.** The shop frontend's first pull
  request, for a page that opens at once from the store, was merged and taken back on the same day.
  A tag keeps the code, and nothing says what went wrong. ([F#1], [F@b244b4e])

**Small traps**
- In Workbox the first rule that matches wins. A rule for pictures did nothing for the shop's,
  because their addresses also begin with `/api/v1`. **Still happening (F).** ([F@ccb62eb])
- An iPhone allows notifications only for a page that was added to the home screen. Elsewhere `Notification`
  may not exist at all, so look before you use it. ([F@ccb62eb])

## Websites

For pages that are built once and served as files. The website is made with Astro.

**Do**
- **Check the pages that were built, not only the code.** After every build a script follows each
  link, picture and `#section`, and fails on anything inline. A second one weighs the pages: at most 100 KB
  of HTML, CSS and JavaScript each. ([H@3693dc4], [H#7], [H#12])
- **Plan how new content reaches the live site, down to the last step.** When an app has a new
  release, a daily job builds the website again. Then the owner has to start it on the server by
  hand, which was a choice. The desktop client's 2.8.0 came out on 16 December, and on the 21st the
  site still offered the version before. The job [failed on
  purpose](https://github.com/conectionist/romanian_whist_site/actions/runs/50027009307) on five
  days in a row to say so. Let the server fetch the new image itself. **Still happening (H).**
  ([H#13], [H#16])
- **Let the build fetch what changes, keep a copy for when it can't, and never publish the copy.**
  The website reads the newest release of each app from GitHub. A build for a test may use the
  stored one and says so in its log. A build that is published stops. ([H#5], [H#16])
- **Allow nothing inline from the first page on.** One short security policy then fits every page:
  only files from your own address. Astro needs `build.inlineStylesheets: 'never'` and `vite.build.assetsInlineLimit: 0` for that. The shop frontend added its
  policy after six months. In the next four days pictures, the PDF export and some styles stopped
  working, one after the other. ([H#1], [H#3], [F#34], [F#38])
- **Make each page work without JavaScript, then add to it.** The menus are `<details>`, each screenshot is
  a link to its file, and every download is listed. Tests switch the scripts off. ([H#3], [H#5],
  [H#7])
- **Pick the first language by the browser's time zone, once.** That needs no cookie, no list of
  countries and no question to a server. A language that the visitor picks wins, crawlers are left
  alone, and Back still works. ([H#1], [H#3])
- **Take the language along in the link when you send a visitor to another address.** Two addresses
  can't share what the browser has stored, so the website's link to the game ends in `?lang=ro`. ([H#19])
- **Turn GIFs into short videos without sound.** A GIF of 5 MB would have broken the page's limit
  alone. As videos, the clips are 21 to 412 KB. Give each one a still picture and a pause button,
  and don't start it by itself for a visitor who asks for less motion. ([H#7])
- **Say what each page is, for search engines and for shared links.** That takes a title, a
  description, one fixed address, its twin in the other language and a sharing picture. The build
  fails when one of the tags for sharing is missing. ([H#12])
- **If links to other sites open in a new tab, say so to a screen reader.** The website adds a few
  hidden words, and its build checks every link. ([H#10])

**Avoid**
- **A background sized by the height of the page.** On a phone the pages are tall. The light spot
  behind the title grew with them and lay under other text, which became too faint to read. A fixed
  size ended it. ([H@37e4134])

**Small traps**
- Astro 7 moves `dev` and `preview` to the background when it notices a coding agent, and a test that
  started them loses them. `--ignore-lock` keeps them in front. ([H#3])
- Astro 7 drops the space between two inline elements when it shortens the HTML. Write `{" "}`.
  ([H@764fe37])
- A picture imported in a script for the browser is copied into the build whole, 9 MB of them here.
  ([H@b0d5866])
- A font package's style sheet for a single alphabet may lack `unicode-range`. The browser then loads the extra
  letters on every page. ([H@21d616e])

## Phones and touch screens

**Do**
- **Try it on a real phone before you build the phone version.** After two reviews at emulated
  sizes, names were 6 to 7 pixels high on the owner's phone. Every later try changed the design
  again. Each of the three times that the website's owner tried it on a phone, something changed
  that no test had shown. ([W#8], [W#11], [W#49], [H#7], [H#9], [H#19])
- **Take the smallest size from a real browser with its bars showing.** A phone of 832 × 384 in full
  screen had 754 × 247 left, and the app was built for 360 of height. ([W#8], [W#11])
- **Expect the on-screen keyboard.** It made the window "too small", the field lost the focus, the
  keyboard closed, and nobody could type. A test browser has no keyboard: one test shortened the
  window, where a real keyboard may only cover it. ([W#11], [W#64])
- **Decide by the pointer that pressed, not by the kind of device.** ([W#8])
- **Put nothing only in a tooltip.** A finger can't open one. ([W#55], [W#56], [W#61])
- **Test touch targets by asking what lies under the point.** Two sliders had large enough areas,
  and they overlapped. ([W#8])
- **Put a slider back when the finger turns out to scroll.** The browser moves it at the first
  touch. ([W#61])
- **Treat "installed", "full screen by button" and "no full screen" as three cases.** An iPhone's
  browser has no full screen. ([W#11], [W#79])
- **Give every swipe a tap that does the same.** In the Android mock-up a card is played with a
  flick or with two taps, and a sheet closes by dragging it, with Back, or with a tap beside it.
  *Precaution.* ([A#1])
- **Leave zooming with two fingers on when you handle swipes yourself.** `touch-action: pan-y` over the whole screen
  switches it off, and `pan-y pinch-zoom` doesn't. Count the page as enlarged only from a zoom that people can see:
  after a phone is turned it can stay enlarged by a few percent. ([H@a26323f], [H@8297c43])

**Avoid**
- **A window that grows and shows less.** Full screen made the table taller, and the scores had no
  room left. ([W#14], [W#19])
- **Opening another app after waiting for the server.** Safari on an iPhone allows a new window only
  as the direct result of a tap. The shop frontend saves the order first and then opens WhatsApp, so
  on an iPhone the page replaces itself, and the customer never sees that the order was saved. The
  order of the two steps has been changed twice. The repair, which opens the window first, has been
  on a branch since 8 August 2026. Or show a button on the page that confirms the order. **Still
  happening (F).** ([F@bc432ea], [F@3abc059], [F@8d521a1])

**Small traps**
- After a fast swipe the browser goes on moving by itself, and the next tap only stops that. `preventDefault()` on
  the sideways `touchmove` prevents it. The listener must not be passive. ([H@d8766de])

## Android

No Android app has been finished yet. The Android client is a plan, and the shop's Android app is a
skeleton that builds. What is marked *Precaution* comes from the plans and the skeleton, and what is
said here about Android and Google Play was checked in Google's documentation on 25 December 2026.

**Do**
- **Settle before the first upload what can't change after it.** The application id is fixed for
  good. *Precaution.* ([A#2])
- **Sign the release, and let CI prove it.** The shop's Android app offers one kind of file to
  "install on Android devices" and another to "upload to Google Play". Neither is signed, and
  Android [installs only what is signed](https://developer.android.com/studio/publish/app-signing).
  CI had the settings for signing, but no build file read them. Run `apksigner verify` on the very file that you
  publish. **Still happening (M).** ([M#2], [M@edde2ce])
- **Run Android's own linter from the first day.** `./gradlew lintDebug` needs no preparation. In the shop's Android
  app it took 43 seconds together with the tests, and found 16 things to look at, most of them old
  versions, and no errors. CI has never run it. Its lint job names two other linters, both commented
  out since the first workflow. **Still happening (M).** ([M@b56da71])
- **Find your testers early.** Before an app can go public, a personal account opened after 13
  November 2023 [needs 12 testers who stay for 14 days in a
  row](https://support.google.com/googleplay/android-developer/answer/14151465). The plan ends at
  the closed test and doesn't mention this. An [internal
  test](https://support.google.com/googleplay/android-developer/answer/9845334) takes up to 100
  people. The shop's Android app, meant for a few, plans to use that. *Precaution.* **Still
  happening (A).** ([A#2], [M@3ca70a3])
- **Register as a developer even if you hand the app out yourself.** Google is starting to ask for a
  registered developer behind every app, wherever it was downloaded from. That began in four
  countries on 30 September 2026, and [goes to the rest of the world from January
  2027](https://developer.android.com/blog/posts/android-developer-verification-2027). After that,
  an unregistered app can be installed only in a longer way, meant for experienced people. The
  shop's Android app is offered on a release page. *Precaution.* ([M@edde2ce])
- **Build C++ code for 16 KB memory pages.** Google Play requires it, and from 1 February 2027 it
  [refuses updates without it](https://developer.android.com/guide/practices/page-sizes). NDK 28 and
  later do it by themselves, but ready-made libraries have to be built again. The plan has C++ in
  the app and doesn't mention this. *Precaution.* **Still happening (A).** ([A#2])
- **Choose the layout by the window, not by the device.** Split screen and foldables then need no
  special case. *Precaution.* ([A#1])
- **Say in the manifest that a game is a game.** From Android 16, large screens [ignore an app's
  wish to stay sideways](https://developer.android.com/about/versions/16/behavior-changes-16),
  except for games: `android:appCategory="game"`. *Precaution.* ([A#2])
- **Count the system's text size once.** With text at 130%, the mock-up's pages grew 2.6 times on a
  tablet: the setting enlarged the text, and it had also chosen a layout that is drawn larger.
  ([A@8f1e990])
- **Expect Android to end your app in the background.** Decide for each screen what has to come
  back: a half-filled form, an open sheet, a game in progress. Try it with `adb shell am kill`. *Precaution.*
  ([A#2], [A#4])
- **Decide what the phone's backup may hold before you store a login.** The template switches
  backups on, with empty rules, so nearly everything the app keeps goes in. The shop's Android app
  still has it like that, and is to keep login cookies. Its plan keeps the phone's id out of them,
  and doesn't say the same of the login. *Precaution.* **Still happening (M).** ([M@2a66199],
  [M@3ca70a3], [M#4])
- **Make Back harmless.** During a game it opens the pause menu, so a stray gesture never throws the
  game away. *Precaution.* ([A#1])
- **Ask for a permission where the user can see the reason.** The lobby says what notifications are
  for, and asks after a tap. Nothing is asked at launch. *Precaution.* ([A#1])
- **Give the test build its own id, name and icon.** It then installs beside the real app. Allow
  plain HTTP and a test server's address only there. *Precaution.* ([A#4])
- **Keep the settings for plain HTTP in a file that only the test build has.** That is `src/debug/res/xml/`. The
  shop's Android app has them inside `<debug-overrides>`, where Android [reads only
  certificates](https://developer.android.com/privacy-and-security/security-config). It skips the
  rest without a word, and the linter doesn't notice. The app has no network code yet, so nobody has
  either. *Precaution.* **Still happening (M).** ([M@b56da71])
- **Upload what makes crash reports readable, with every release.** That is R8's mapping file and
  the symbols of the C++ code. *Precaution.* ([A#3])

**Small traps**
- `versionCode` has to grow with every upload. Made from a version X.Y.Z as X × 10,000 + Y × 100 + Z, it works
  only while Y and Z stay below 100. In the shop's Android app it has been 1 in every build. ([A#3],
  [M@00a1e2d])
- A flavour with its own `applicationIdSuffix` changes the package name, and the template's test on a device still
  expects the old one. In the shop's Android app nobody noticed, because that test has never run.
  ([M@7056f83])
- An action can stop working while your code stays the same. `setup-android@v3` installs a package called `tools`,
  which Google has removed. The shop's Android app hadn't changed for 13 months, and its next CI run
  failed before it built anything. Version 4 of the action works. ([M#3])

## Playwright and Vitest

**Do**
- **Poll everything that follows a resize, a tap or a message.** `setViewportSize` returns before the page has
  reacted, so a single reading races it. Use `expect.poll`. ([W#61], [W#79])
- **Find races with the `slowMo` launch option.** It doesn't delay clicks made inside `page.evaluate`. ([W#81])
- **Wait until `document.getAnimations()` is empty before a tap.** Taps on a moving hand hit the next card in a third of
  the runs. ([W#11])
- **Break the network on purpose.** Fail or hold requests, and hold back messages with `routeWebSocket`. ([W#27],
  [W#45])
- **Send real touches where a gesture matters.** In Chromium, `Input.dispatchTouchEvent` zooms, flicks and scrolls as a
  finger does. Made-up pointer events missed the tap that a swipe swallows. ([H@6d56e7f],
  [H@d8766de])
- **Switch the scroll bars back on.** Playwright's Chromium hides them, so no test shows what they
  cover. ([W#54], [W#57])
- **Set the time limit once, in the shared settings, for the slowest machine.** Vitest's 5 seconds
  failed CI three times in two days, in three files, and each fix covered one file. ([W#74], [W#76],
  [W#79])

**Avoid**
- **Unit tests without a DOM when you write your own components.** The class that moves the keyboard
  has no unit test, and at least four bugs were found in it later. **Still happening (W).** ([W#23],
  [W#25])

**Small traps**
- `toHaveURL` with a pattern is true at once if the page you are leaving matches it too. Compare the whole
  address. One such check is still in the website's tests, and has turned CI red once. **Still
  happening (H).** ([H@a304204], [H@ea13c39])
- `toBeVisible()` doesn't wait for a picture to load. ([H@c420e21])
- Start listening for an event before the step that causes it, in a call of its own. ([H@d759dac])
- A picture of the whole page doesn't load lazy images. Load them first. ([H@4b83b8c])
- On Node 25 tests that upload a file can hang. They pass on 24 and 26. ([F@0601c02])

## TypeScript, Vite and npm

**Do**
- **Put pictures through the bundler, so that their names hold a hash.** They can then be cached for
  good. Under plain names the browser asked about each one again after an hour. ([W#45])
- **Let a tool find unused exports.** `noUnusedLocals` doesn't see them, and four reviews did. ([W#3], [W#5],
  [W#7])
- **Keep nested repositories out of Vite's scan and watch.** ([W#1])
- **Use one Node version everywhere.** The web client's unit tests run on Node 24, and its image is
  built with 26. The website has the same mix. There the older npm on the owner's computer wrote a
  `package-lock.json` that the image's npm refused, and every check on that computer had passed. Write that file
  with the image's npm, and build the image after each update. The shop frontend is tested on Node
  24 and built with 25, which has had no support since June 2026. Take one marked LTS, which is
  supported for years. **Still happening (W, H, F).** ([H@9902796], [H@4707ae0], [F@756a76e],
  [F@0601c02])

**Avoid**
- **Starting without a linter and a formatter.** The strict compiler is the only automatic check of
  the code. The website lacks both too. The shop frontend has a linter that can't start. ESLint 9
  wants its settings in `eslint.config.js`, and the project still has the older file. After each new major version
  of a tool, start it once. **Still happening (W, H, F).** ([H#3], [F@bf26099], [F@0601c02])

## Docker, Caddy and deployment

**Do**
- **Test the shutdown in CI too, by its exit code.** The server lets games finish first, and one of
  two compose files still killed it after 30 seconds. The server's CI now stops one image that
  nobody plays on and one with a game running, and reads the log of both. ([W#13], [S#18])
- **Harden the container that faces the internet, and test it hardened.** The first test ran it
  without those settings. The website's CI starts the server's own compose file, behind a second
  Caddy that stands in for the server's. ([W#5], [S#13], [H#16], [H#17])
- **Send the security headers on error answers too.** In Caddy an error skips them unless `handle_errors` sets
  them again. Compression has to be set there again too. ([W#5], [H@c5ee44a])
- **Put long cache rules on successful answers only.** Otherwise a missing file is remembered for a
  year. Caddy needs 2.9.1 or later for this. An older Caddy takes the rule for the name of a header
  and says nothing. ([W#5], [S#13])
- **Keep one copy of the security policy, and compare every file that sends it.** ([W#5], [S#18],
  [H@2e1f493])
- **Try each new file type on the production server.** WebP pictures worked on the development
  server and gave a 404 on the real one. ([W#3], [W#5], [S#11], [H#3])
- **Run the whole image build in CI early.** A `.dockerignore` left out a file that the type check needed.
  ([W#5])
- **Choose the build image by what your tools ship.** TypeScript 7 has no build for Alpine. ([W#5])
- **Leave `.env*` and `.npmrc` out of the build at every depth.** *Precaution.* ([W#5])
- **Give the build an argument that changes when it reads something from outside.** Otherwise
  Docker's cache keeps the old answer. The website passes the number of the CI run. ([H@c82ff80])
- **Pass a token to a build as a secret, not as an argument.** Arguments can be read in the image's
  history. ([H#5])
- **Keep the old files through a deployment.** Tabs that are still open ask for them. *Precaution.*
  ([W#45], [S#13])
- **Replace each file whole.** Copy it under another name, then rename it. A plain copy over the old
  files gave a file cut short in 5 of 8,482 reads. Copy `index.html` last, because it names the others.
  ([S#13])
- **Give the image a health check that it can run.** A small image has no `curl`, so the server can ask
  itself. Count a server that is stopping as healthy, or it may be replaced in the middle of a game.
  Answer 1 for unhealthy, because Docker keeps 2 for itself. ([S#18])
- **Make the image's build fail when a library is missing.** Run `ldd` on the program in the final
  image. ([S#13])

**Avoid**
- **Different images under one version.** The website's `1.0.0` has been built four times. The page
  shows the same version and commit for all of them, and you can't go back to yesterday's by name.
  Give each build a tag of its own as well. The shop frontend's `4.1.0` was built in October and again,
  with other code, in November. *Precaution.* **Still happening (H, F).** ([H#16], [F@b2cc11a],
  [F@fc80c96])
- **`immutable` on a file whose name never changes.** The shop frontend's nginx tells browsers to keep every
  script and picture for a year without asking again. For names that hold a hash that is right. `bootstrap.js`
  and `logo.jpg` keep their names, so a new one doesn't reach people who have the old. *Precaution.*
  **Still happening (F).** ([F@924b95f])

**Small traps**
- Compose names volumes after the project, so a new project name starts with empty ones,
  certificates included. ([W#53])
- A port published on Docker's bridge can be reached by every container on the machine. ([W#5])
- A bare `docker compose build` builds all images at once. ([W#5])
- Docker passes IPv6 visitors on from its own gateway, so a limit per address counts them all as
  one. Leave out the AAAA record, or give the network IPv6. ([S#18])
- An `add_header` in an nginx `location` drops every `add_header` of the server block around it. ([S#13])
- `mv` puts a file inside a folder of the same name and reports success. `mv -T` fails. ([S#13])
- `docker image inspect` gives a size that depends on how Docker stores images. Add up the layers in `docker history`. ([S#13])
- `nice docker build` slows only the command, not the build. Put `nice` in the `Dockerfile`. ([S#13])
- A new package on GitHub's registry is private until you make it public. ([S#13])
- BuildKit writes each `RUN` line into its log. A search for your own error message also finds the
  command that would have printed it. ([H@29b5726])
- When the folder that a volume goes into doesn't exist, Docker makes it as root, in your checkout
  too. ([H@3780a85])
- `docker compose down` removes every service of the project, not only the one that you started last. ([H@7fb278e])
- Caddy adds a `Via` header to what it passes on. `header -Via` takes it off. ([H@41f4f3b])
- Compose gives a container only the variables that its file names. A setting that stands only in
  `.env` does nothing, and nobody is told. It happened to the shop backend's proxy settings, and its
  cookie settings are commented out in the same way today. ([B@8983c5b])
- Quote every setting in a start script. Without the quotes `*` became a list of file names, and the
  server refused to start. ([B#40])
- When you change a container to a user without special rights, the folders that it made before
  still belong to root. The shop backend could no longer write its log. ([B@9b090da], [B@dec6644])
- In nginx the first `location` with a matching pattern (`~`) wins. A second rule for fonts did nothing,
  because the first one had them in its list. ([F@7d78399])
- A `.dockerignore` that git ignores exists only on your computer. The shop frontend's stands in its own `.gitignore`.
  ([F@c45af9c])

## Python and FastAPI

**Do**
- **Run a type checker and a linter from the first day.** Python finds a wrong method name only when
  the line runs. The shop backend calls `isdir()` on a `Path`, which has only `is_dir()`, in four places. So a new
  product with a picture that should be refused politely ends in an error 500 and leaves its files
  behind. No checker has ever run there. **Still happening (B).** ([B@1963772], [B#46])
- **Put the login check on the router, not on each function.** `APIRouter(dependencies=[Depends(...)])` covers every address in it, also
  the next one. Give the public addresses a router of their own. **Still happening (B).**
  ([B@91324f8])
- **Handle unexpected errors in one place.** FastAPI's `exception_handler` can do it for the whole program. The shop
  backend has 145 `except Exception`, and 31 of them say nothing. One caught its own refusal, because `HTTPException` is an
  exception too, and turned a clear 409 into a 400. **Still happening (B).** ([B@d639a1b], [B#46])
- **Turn a model into JSON the same way for the cache and for the answer.** `model_dump(mode="json")` turns dates into
  text. A plain `model_dump()` doesn't. ([B@ebc056d], [B@7e85d6b])

**Avoid**
- **Reading form fields as text and converting them by hand.** The shop backend's `int(float(price))` makes 15 of
  15.99 without a word. Declare the type in the function, and FastAPI refuses what doesn't fit.
  **Still happening (B).** ([B@d639a1b], [B#46])
- **Several workers for a program that keeps something in memory.** Each worker is a program of its
  own. In the shop backend each had its own statistics, so it went back to one worker. Both also
  tried to create the tables at the start, and one failed. ([B@2ef5776], [B@dbe08b3])
- **A background task that ran for the first time in production.** The shop backend's clean-up task
  failed twice on the evening it was released: first an import was missing, then MySQL refused its
  command. Nobody is waiting for the answer of such a task, so call it from a test. ([B@eebb673],
  [B@598075d])

**Small traps**
- When two functions have the same address, the first one answers and the second never runs. FastAPI
  says nothing. ([B#46])
- A model of your own called `List` hides the `List` of `typing`. ([B@ca88161])
- `python:slim` images have no time zones. Add the `tzdata` package. ([B#35])
- Uvicorn trusts a proxy on the same machine unless you start it with `--no-proxy-headers`. ([B#40])
- Phones store how a photo was held beside the picture. Turn it with Pillow's `ImageOps.exif_transpose`, or it lies on its
  side. ([B@8d54a69])
- Take the type of a picture from its content. The shop backend called every one `.jpg`. ([B@09b7fc5])

## Databases and migrations

**Do**
- **Try each migration on a copy of the real data.** One in the shop backend deleted categories, and
  failed where a list still used one of them. An empty test database has no such list. The
  correction came nine minutes after the merge, and a second migration had to repair what the first
  had left half done. ([B#15], [B@aaaf776], [B@fcb4fb3])
- **Write each step so that it can run twice.** MySQL saves after every change to a table, so a
  migration that fails halfway can't be taken back. ([B@fcb4fb3], [B#48])
- **Test with the version that runs live.** The shop backend went from MySQL 8.0 to 8.4 in September
  2025, and its tests still use 8.0. *Precaution.* **Still happening (B).** ([B@4c584de], [B#48])
- **Load a backup into a second database, look at it, and only then change over.** The shop
  backend's restore script empties the live one first, and checks only that the file isn't empty.
  *Precaution.* **Still happening (B).** ([B@f0bf035], [B#48])
- **Start backups automatically, and copy them to another machine.** The shop backend's are started
  by hand and stay on the same disk. One that was cut off stays too, and counts among the ten that
  are kept. *Precaution.* **Still happening (B).** ([B@07b8997], [B#48])
- **Write the unit of an amount into its name.** The shop backend's prices are in whole lei, and
  four descriptions say cents. **Still happening (B).** ([B#46])

**Avoid**
- **Describing the tables in more than one place.** The shop backend had them in an SQL file, in the
  models and in the migrations. They drifted apart, and a key of type `TINYINT` no longer matched an `INT`.
  ([B#3], [B@28e0dea], [B@eb702d4])
- **Marking rows as deleted without working out what follows.** Deleted categories still held their
  place in the order, which had to be unique. Two pull requests worked around that, and a third took
  the marking out on the same day. Orders still accept deleted products. **Still happening (B).**
  ([B#13], [B#14], [B#15], [B#42])
- **Leaving a text length at the drawing tool's default.** It was 45 characters, and the shop
  backend had to widen it five times, one column after another. Look at the longest real text first.
  ([B@0e175a0], [B@d25d729], [B@b5fbb3e], [B@a3ef914], [B@b0e635f])
- **Deleting a row before you decide what happens to the rows that point to it.** Deleting a
  category gave an error until the shop backend handled them. ([B@a98d8f6])
- **Reading in pages with `offset` while the loop changes the rows.** The shop backend's message to all
  subscribers leaves out some when others are switched off on the way. It takes more than 500 of
  them. Continue after the last number instead. *Precaution.* **Still happening (B).** ([B@020095b])

**Small traps**
- MySQL refuses a `DELETE` that has both a short name for the table and a `LIMIT`. ([B@598075d])
- Alembic's `env.py` is your own code, and may ignore the address that you pass. The shop backend's does,
  so a trial on a copy would have changed the live database. ([B#48])

## Logins and sessions

**Do**
- **Write into each token what it is for, and check it.** For six months the shop backend took the
  long-lived token, meant only for getting a new short one, at every admin address. ([B@c46e849])
- **Put a random number into each token.** Two made in the same second were identical. ([B@4d0cbb1])
- **Keep tokens in `HttpOnly` cookies, and only their hash in the database.** The shop backend also gives
  out a new long-lived token at each use, and checks the `Origin` of requests that change something. The
  shop frontend kept them in `localStorage` for six months, where every script on the page can read them. The
  move took 286 lines out of it. ([B#29], [B@4d0cbb1], [B@c6fb41f], [F#39], [F@bc731e1])
- **Lock the row while a token is exchanged for a new one.** Otherwise several requests at once can
  all succeed with the same one. **Still happening (B).** ([B@c6fb41f], [B#46])
- **When several requests find the login expired at once, renew it once and let all of them wait for
  that.** Otherwise each renews it, and one ends the other's. The plan for the shop's Android app
  asks for the same: ten refusals at once, one renewal. ([F@a23700a], [M@3ca70a3])

**Avoid**
- **Taking the same browser and system for the same device.** In the shop backend a new login ends
  the older one from the same kind of browser and system, and so does each renewal of a login. So
  two office computers sign each other out. The shop's Android app would meet the same fault. For
  this scan the backend's own code was given the name that the app is to send, and every phone came
  out as "Android on Android (Tablet)". So a login on one phone would end the app's session on
  another. Let each phone send an id of its own, and compare that. The app's plan first called this
  optional. Now the login phase waits for it. **Still happening (B).** ([B@061f6a9], [M@3ca70a3],
  [B#49], [M#4])
- **Renewing a login when the renewal itself was refused.** The shop frontend asked for ever, in
  September 2025 and again in February. Leave the address for renewing out of the code that repeats
  requests, and test it with a login that has ended. ([F@8723c94], [F@1e5a73e])

**Small traps**
- An end time without a zone is read as local time, and a good login then looks expired.
  ([B@7e455b1])
- One message for every limit confuses people. After too many failed logins the shop backend says
  "Too many orders". ([B@e2c3f57])

## Python scripts and tools

**Do**
- **Read source code with a tokenizer, not with a search.** A simple search took `//` in a web
  address for a comment and missed comments that spanned lines. ([D#89])
- **Use one exit code for "found problems" and another for "could not check".** Take neither of them
  to be 1, because Node ends with 1 by itself when a script crashes. The website's check ends with
  20 when a link is wrong. ([D#89], [D#116], [H@80394a0], [H@5b767fb])
- **Keep a tool's pinned version in one place that CI reads too.** ([D#116], [D#119], [E#70],
  [E#74])
- **Install tools with `pipx` on Debian and Ubuntu.** Newer versions block `pip` for the system Python.
  ([D#18])
- **Make a tool write the same bytes each time.** Importing four pictures again also rewrote every
  font. The website's tool for sharing pictures still writes other bytes in about one run in six.
  ([W#7], [H#21])

**Avoid**
- **Tools without tests.** Reviews found bugs in each of the desktop client's comment checkers and
  in its format script, and they still have no tests. The engine's copy of the lint script passed
  over files that it couldn't check, and reported no problem. The website tests its own. **Still
  happening (D, E).** ([D#89], [D#94], [D#116], [D#146], [E#74], [H#10])

---

# Part 3: What each project still gets wrong

Most important first. "None" in the last column means that no open issue covers it.

## romanian_whist_desktop, on 24 December 2026

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| macOS downloads don't open | Reported as "damaged"; needs macOS 26 and Apple Silicon | Sign the app; set the minimum version | [D#59], [D#64] |
| Windows and macOS packages are never started | CI checks only the files in them | A start-up test like the Linux one | None |
| Licence texts missing from the downloads | v2.8.0 holds only one library's notice | Install `LICENSE` and Qt's licences; check in CI | None |
| A missing macOS runner turns the main branch red | The newest commit is red and its release step was skipped | Retry automatically; don't let it block the rest | None |
| Nothing requires green checks | The main branch only blocks deletion and force pushes | Require the checks. CI skips Markdown-only changes, so those need a passing stand-in | None |
| Large changes released at once | 15 to 20 minutes from merge to release | A day of use before the version bump | None |
| Very large pull requests | 10,672 lines in one on 13 December | Split by step; agree a size limit | None |
| Windows-only compiler errors | Three pull requests in eight days; `-Wshadow` still off | Add `-Wshadow` and `-Wconversion` to the flags | None |
| Debts that grow | `NewGameDialog.cpp` 1,576 lines, `MainWindow.cpp` 826, six copies of the panel code | Do the open issues before the next feature there | [D#164], [D#165] |
| Pause can be released by the wrong part | Two writers, one flag; found by reading, not seen in play | A separate flag for the round's pause | [D#108], [D#109] |
| Thread checker not in CI | Run by hand, triaged by eye | A CI job for the threading tests | [D#157] |
| Tests that depend on time or skip in silence | 324 lines with a fixed wait; five silent helpers | Wait for events; use the strict helper | [D#156], [D#163] |
| Keyboard use found only in review | Four interface changes in a row | A keyboard test for each new screen | [D#99] in part |
| Nothing is saved between runs | Language asked at every start | Save the settings | [D#98] |
| No version shown in the app | Users can't say what they run | An About box | [D#102] |
| Out-of-date documents | `LOCAL_VERIFICATION.md`, and the branch named in `CLAUDE.md` | Correct both; name functions, not lines | [D#161] in part |
| A failed download fails the build | Two tools fetched with plain `curl` | `--retry`, or a cache | None |
| Repository settings | Secret scanning and dependency updates off; 50 branches; artifacts kept for the default time | A few settings and one line in the workflow | None |

**Limits of this scan.** No pull request has a review on GitHub, so what reviews found comes from
descriptions and commits. The CI logs from September had expired, so those causes come from
annotations and fixes. That the stray system file stops the app on old Windows versions was
reasoned, never tested.

## romanian_whist_web, on 24 December 2026

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| Most tests never run in CI | 2,395 picture tests and 313 end-to-end tests run by hand | Add the end-to-end tests to the Docker job, which already has the server and Chromium; then the picture tests, in parts | None |
| Only Chromium is tested | Safari and Firefox never tried; an iPhone-only button nobody has seen | Add WebKit and Firefox to Playwright's settings; try one iPhone | [W#62] in part |
| A second Enter can bid or play a card | After "I'm here" on a notice; it can't be undone | Ignore a repeated Enter, and let go of the picked bid | [W#78] |
| A port clash turns CI red | 3 of 14 attempts on 24 December, cause unknown; publishing skipped twice | Don't publish port 443 in the test; choose free ports | None |
| Nothing protects the main branch | No required checks; even deletion and force pushes are allowed | A rule that requires the checks | None |
| The keyboard is lost when a dialog closes | Focus lands on nothing, since 19 November | Fix the order, and add unit tests with a DOM | [W#24], [W#25] |
| No screen reader ever tried | All checks read attributes in Chromium | An hour with NVDA and VoiceOver | [W#29] |
| A phone held upright cuts the lobby off | Lists run past the edge, and names don't show | The narrow layout that New Game already has | [W#66] |
| Large changes released on the same day | 2.0.0 came three hours after its last 2,970-line part | A day of use before the version bump | None |
| Files that grow | `renderer.ts` from 403 to 1,159 lines in eleven days | Split it before the next table feature | None |
| Known limits hidden in merged pull requests | 38 in seven of them | An issue for each, or a known-issues file | None |
| Rules with no script | No linter, no formatter, no check of the comment rules | Copy the desktop client's scripts; add a linter | None |
| No release notes | Seven tags, no changelog | A changelog that the version bump checks | None |
| Tests that depend on time | 53 lines with a fixed wait; two known races left | Wait for events; run once with `slowMo` before a release | None |
| Table pictures and fonts are asked for only once | One lost request, and they stay missing | The retry that the cards have | None |
| The old name "the page" | Almost 600 lines with the word, not all in that sense, and text that players read | The owner's decisions, then one area at a time | [W#53] |
| Repository settings | 45 branches; dependency updates off; `ubuntu-latest`; actions pinned to tags | A few settings and lines in the workflow | None |

**Limits of this scan.** What reviews found comes from descriptions and commits, since GitHub has no
review here either. The failure rates of flaky tests are the project's own numbers. Nobody has
confirmed that the fix for missing cards ended them for real players.

## romanian_whist_server, on 25 December 2026

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| The public plan names a weakness of the machine | It says that SSH accepted passwords on 18 November, and the README names the game's address | Follow `docs/vps-hardening.md`, then take the line out of the plan | None |
| A forgotten table never closes | An open tab keeps a table with no running game for ever. About 14 addresses could fill all 400 places in an hour | Close it after 30 minutes without a message | [S#28] |
| Sanitizers, Clang and the chaos test run only by hand | 1.0.0 had no thread check, and the pull request for 1.1.1 names none of them | CI jobs for them, with a chaos test of a few minutes | None |
| No time limit in CI or on tests | A hang would run for six hours | `timeout-minutes` on each job, `TIMEOUT` on the tests | None |
| Nothing protects the main branch | No required checks; even deletion and force pushes are allowed | A rule that requires the checks | None |
| The limit on fast games is an estimate | Four at once, never tried beside normal games | A load test with both kinds | None |
| The published image is not the tested one | It is built a second time. The plan accepts the risk | Push the image that was tested | None |
| Rules with no script | No formatter, no linter, no check of the comment rules | Copy the desktop client's scripts | None |
| No release notes | Four tags, no changelog | A changelog that the version bump checks | None |
| Two harmless names are refused | "LowRisk" and "Ducking", because of an old rule in the engine | Engine 7.0.0, then the server, then the web client | [S#34] |
| The old name "the page" | Almost 200 lines with the word, not all in that sense | The owner's decisions, then one area at a time | [S#32] |
| Repository settings | Secret scanning, push protection and dependency updates off; 23 branches; `ubuntu-latest`; actions pinned to tags; no logs after a time-out | A few settings and lines in the workflow | None |

**Limits of this scan.** What reviews found comes from descriptions, commits and the plan, since
GitHub has no review here either. The load figures and failure rates are the project's own. The
machine itself was not looked at, so what the plan says about it may have changed since 18 November.

## romanian_whist_engine, on 25 December 2026

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| A missing macOS runner turns the main branch red | 25 times so far. The newest commit is red, and four red runs were never started again | Retry automatically; don't let it block the rest | None |
| Fixes wait for a breaking release | Much stronger computer players since 17 December, and no app has them | Release 7.0.0. Next time, release before the breaking change | None |
| The four strengths are not what they promise yet | The top two are almost level, and 4.5% of their choices in the reviewed situations are still bad. The target is none | The steps left in the plan, each one measured | [E#81] |
| "No card" is used as a card number | A shift by 255, which C++ leaves undefined. Ordinary games don't reach it | Check for it before use; decide what a simulated player without a card does | [E#16] |
| A computer player works from its own copy of the table | If the copy is wrong, it plays a poor card and nobody is told why | Give it the real position | [E#17], [E#29] |
| Functions nobody can take in at once | Nine over the linter's limit of 25, the worst at 188. Four faults were found in them | Split them once the faults are fixed | [E#73] |
| One chance is worked out too low | It counts the cards of an opponent who can't win the trick | A few lines, then a measurement | [E#28] |
| Nothing requires green checks | The main branch only blocks deletion and force pushes. One pull request in December was merged before its run went red | Require the checks. CI skips changes to documents, so those need a passing stand-in | None |
| Clients are compiled by hand before a release | Most of the server could not be, for want of its libraries | A CI job that builds each client against the change | None |
| Old comments break the rule | 217 older ones are longer than three lines, and some words are in capitals for emphasis | One area at a time, or leave the ones that document the library | None |
| Two clients have their own copy of the card order | A change to one doesn't reach the other | Move it into the engine | [E#46] |
| Repository settings | Secret scanning, push protection and dependency updates off; 54 branches; three `-latest` images; no time limit on most tests | A few settings and lines in the build files | None |

**Limits of this scan.** The points and percentages are the project's own measurements. The CI logs
of August and September had expired, so those causes come from commits and pull requests. Work that
had not reached the main branch was left out.

## romanian_whist_terminal, on 25 December 2026

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| Downloads that start only on new systems | Linux needs Ubuntu 24.04. The Mac file needs Apple Silicon and macOS 26 | Build on an older Ubuntu; set the oldest macOS and both processor types; check the files in CI | [T#55] |
| The Windows program needs a library it doesn't bring | It asks for the Visual C++ runtime, which a fresh Windows doesn't have. The README doesn't say so | Link the runtime in with `/MT`; check the list of DLLs in CI | None |
| Nobody starts the Windows and Mac programs | CI runs the unit tests there and publishes the program untried | Run `--version` and the demo on each | None |
| Missing checks | No formatter, linter, memory checkers or comment script in CI | Copy them from the engine, as it did from the desktop client | [T#32] in part |
| A missing macOS machine stops merges and releases | 8 times since 23 November, and the build is now required | Retry automatically | None |
| No time limits | A hang would run for six hours; one test has a limit | `timeout-minutes` on each job, `TIMEOUT` on the tests | None |
| Changes to documents can't pass the required checks | The owner starts the build by hand or merges around the rule | A small job that runs and passes for them | None |
| Bare, unsigned downloads | No licence text and no proof of origin | An archive with the licence; GitHub's build attestation | None |
| Release pages are empty | All 21. The changelog describes 2.3.0 and 2.4.0, which were never published | Copy the changelog's entry to the page; correct those two | None |
| A bad setting is ignored | `WHIST_DELAY_MS=fast` plays at normal speed without a word | Decide between a warning and an error | [T#48] |
| Two names that look the same | "Ștefan" and "ștefan" at one table | Compare Romanian letters without case too | [T#41] |
| A resize can mix two layouts | Found by reading, not seen in play | Ask for the size once per frame | [T#37] |
| Its own copy of the card order | A change here doesn't reach the desktop client | Move it into the engine | [E#46] |
| Old comments break the rule | 39 are longer than three lines | One area at a time | None |
| Repository settings | Secret scanning and push protection off; 15 old branches; three jobs on `-latest` images; artifacts kept for the default time | A few settings and lines in the workflow | None |

**Limits of this scan.** The published files were inspected, not started, and nobody has reported
the missing Windows library. That it stops the program on a fresh Windows comes from the file's own
list and from the desktop client's experience ([D#47]). No pull request has a review on GitHub, so
what reviews found comes from descriptions and commits.

## romanian_whist_android, on 25 December 2026

There is no app yet, and nothing has changed since 3 November.

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| The design to follow no longer counts | The plan calls the mock-up the target. The owner replaced it in December, in [W#49] | Say so at the top of the plan, and take the phone's table from the web client | None |
| The bids cover the other players | In the mock-up, in a round of eight, on common phones with four to six players | Goes away with the web client's table. Add the number of cards to the planned layout tests | None |
| The plan is out of date | It says that the server isn't built. Two documents it points to have moved, and a link shows an old version | Check it against the other projects before the first phase | None |
| The server doesn't know what the app needs | Notifications, and accepting the app's previous version, are in neither its plan nor its issues. Saved games and a core that builds for Android aren't started | Issues in the server's tracker | None |
| Two safeguards can't be switched on | Required checks and approval before a release, in a private repository on the free plan | Make it public like the others, or change the plan | None |
| Missing from the plan | The 12 testers, 16 KB pages, time limits and an exact runner image in CI, the script that checks comments | Add them before the first phase | None |
| A GPL app with closed libraries | Notifications, the code scanner, updates inside the app | Add a permission to the licence, or do without them | None |
| Four answers still open | The oldest Android, Google Play only or not, the application id, where connection news appears | The owner decides. The first three before the first release | None |
| The scripts that checked the mock-up are gone | The plan wants to port one of them | Write it again as the app's layout test | None |
| No README and no agent instructions | The repository holds a licence and two documents | Both are planned for the first phase. Write the instructions first | None |

**Limits of this scan.** With no code there is nothing to learn yet about Kotlin, Compose or
Android's own behaviour. That the bids cover the players was measured for this scan, by running the
mock-up in a browser: 8 of 280 combinations of window, players and cards. No pull request has a
review on GitHub, so what reviews found comes from descriptions and commits.

## romanian_whist_site, on 25 December 2026

The site is live, and showed the newest version of both apps on that day.

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| A new release waits for the owner | The owner chose to update the server by hand. From 16 to 21 December the site offered old versions, and from the 17th its daily job failed each day to say so | A timer on the server that fetches the new image and starts it | None |
| Nothing protects the main branch | No required checks; even deletion and force pushes are allowed. A push there publishes an image | A rule that requires the checks. CI skips changes to documents, so those need a passing stand-in | None |
| A test that fails by chance | `header.spec.ts`, line 83: its pattern also matches the page being left. It turned CI red on 2 December. The About tests had the same fault, and were corrected | Compare the whole address, as the About tests do | None |
| Only Chromium is tested | Firefox and Safari's engine ran the tests once, on 7 December. Nobody on the project has opened the site on an iPhone | Both engines in CI, perhaps weekly; one try on an iPhone | None |
| Pictures from an older version | The desktop client has replaced all eight since. The table of what each app can do, asked for on 6 December, isn't there | Run the import tool with each new version; build the table | [H#11] for the table |
| CI depends on a slow download | The browser and its packages, twice in every run. One run was cancelled for it with every test green | Cache them, or use Playwright's own image | None |
| The plan is out of date | It says that the daily job has never run, and its list of open work holds 23 items that are in no issue | Correct it; make issues of what should really be done | None |
| Test runs lock the owner out of GitHub | Each full run asks about every download file. It happened once | Ask only in CI | None |
| Every image of a version has the same name | Four so far called `1.0.0` | A tag for each build as well | None |
| Rules with no script | No linter, no formatter, no check of the comment rules. Few comments break them so far | Copy the desktop client's scripts; add a linter | None |
| Repository settings | No alerts for unsafe packages; `ubuntu-latest`; actions pinned to tags; an older Node on the owner's computer than in the image | A few settings and lines in the workflows | None |

**Limits of this scan.** The live site was only looked at from outside, with a few page requests.
The server itself was not. The numbers of problems found come from the pull requests and the plan,
since GitHub has no review here either. How contrast, sizes and test runs came out are the project's
own measurements.

## online_shop_business_backend, on 25 December 2026

This is a live shop, so its most serious problem is only named here. The owner knows the exact
place.

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| Two addresses change data without a login | Open since August 2025. The owner was told which on 25 December | The check on both is written, with a test that takes its list from the program. Both wait for the next deployment | None |
| Backups | Started by hand, kept on the same disk. The restore script empties the live database before it knows whether the backup is good | A copy elsewhere each night, one trial restore, and a restore that goes through a second database | None; the plan is [B#48] |
| No way back to an older version | The script starts the current code again, and then asks an address that answers 404 | Images named by version in the compose file, and one trial | None |
| Gaps in the login | An ended session can go on for up to 30 minutes. A token can be exchanged more than once at the same moment | Check the session at every request; lock the row | [B#46] |
| Error texts go to the visitor | 184 places | One handler for the whole program | [B#46] |
| The API pages are public | Opened for testing in February, in the file that production uses | Set `ENABLE_OPENAPI_DOCS` to false there, and give testing its own file | None |
| Old answers can stay | They never expire, and a change made while Redis is slow doesn't remove them | An end time for each; clear them all when Redis comes back | None; mentioned in [B#48] |
| Customers' data in the log | Name, phone and address of each order, also of those refused | Log the order's number | None |
| Products | Refusing a new one with a picture ends in an error 500; a price of 15.99 is stored as 15 | `is_dir()`; let FastAPI check the fields | [B#46] for the fields |
| Orders | Deleted products are accepted. A price that changed isn't shown to the customer. Two people with the same name and basket count as one | As the issues say; a number for each order from the page | [B#41], [B#42]; none for the last |
| Meaning read from names | A price per kilogram depends on how a unit is called; whether an address is needed depends on a word | A field for each | [B#36] for the units |
| Times without a zone | The next delivery day is wrong for the first two or three hours of a delivery day | One zone for storage, and Romanian time for the calendar | None |
| CI checks little | No linter, type checker or time limit. The unit tests don't run, and MySQL is an older version than the live one. The step that deletes old images deletes nothing | A few lines each | [B#46] in part |
| Repository settings | No required checks, no alerts, no licence, no tag for any version; nine old branches | Most are a switch in the settings | None |
| Documents that are out of date | The README and the security document describe an older state. 13,117 lines of plans have nothing built | Correct the first two; move the rest out of the way | [B#46] in part |

**Limits of this scan.** Only this repository was scanned. The shop frontend has [its own
table](#online_shop_business_frontend-on-25-december-2026), and so has [the shop's Android
app](#online_shop_business_android_admin-on-25-december-2026). The program wasn't started and the
live shop wasn't contacted, so what happens there may differ. Most problems without an issue come
from reading the code. GitHub no longer has the CI runs from before October 2026.

## online_shop_business_frontend, on 25 December 2026

This is a live shop, so its most serious problem is only named here. The owner knows the exact
place.

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| Customers' text isn't always treated as text | One place, since August 2025. The security policy has stopped the worst of it since February. The owner was told on 25 December | The fix is written, with tests, and waits for the next deployment | None |
| Packages with known faults | CI prints 40, three of them critical, and stays green. The plan for updates was tried in October and not applied | Apply it, axios first; let CI fail | None; the plan is [F@0601c02] |
| Customers' data stays in the browser | The service worker keeps the admin's lists of orders for an hour or longer, also after logging out | Keep only what everybody may see | None |
| On an iPhone the customer doesn't see that the order was saved | WhatsApp takes the place of the page | Try and merge the branch of 8 August ([F@8d521a1]), or show a button | None |
| Computers load the pictures as they were uploaded | Each tile of the shop, up to 15 MB | The backend's 800-pixel picture; right widths in `srcset` | None |
| Lists that end without a word | At most 1,000 products and 250 orders; the totals for baking are added up from those | Totals from the backend | None |
| No way back to an older version | The script stops the page and starts the current code again | Images named by version in the compose file, and one trial | None |
| The linter can't start | Since July 2025 | `eslint.config.js`; the plan has one ready | None; the plan is [F@0601c02] |
| CI checks little | No linter, time limit or real browser. Pull requests into other branches start nothing. The step that deletes old images deletes nothing | A few lines each | None |
| Node 25 | Without support since June 2026. `npm install` may also take other versions than the lock file | Node 24 and `npm ci` | None |
| Whether an address is needed | The page and the backend look for different words in a name | A field for it | None |
| Error texts in English | On the admin's pages | Translate one file | None |
| Search engines | "Not found" pages ask to be listed. The sitemap has only the home page | `noindex` there; a sitemap from the backend | None |
| Pages that exist twice | Three pairs, 80 to 86% the same. The largest page has 1,643 lines | Delete the old ones; share the rest | None |
| Refusals taken for success | Any 409 with an unknown reason | Treat it as a failure | None |
| Repository settings | No required checks, no alerts, no licence, no tag for any version; 21 other branches | Most are a switch in the settings | None |
| Documents that are out of date | The changelog stops at 2.35.0. 40,982 lines of documents, many of them for things already done or never begun | Release notes; move the rest out of the way | None |

**Limits of this scan.** Only this repository was scanned. The page wasn't started as a whole and
the live shop wasn't contacted, so what happens there may differ. Most problems come from reading
the code. The project has never used GitHub's issues, so its history is in the commits and pull
requests. GitHub no longer has the CI runs from before August 2026.

## online_shop_business_android_admin, on 25 December 2026

There is no real app yet. The plan of 7 December 2026 is good, and much of this table is in it
already.

| Problem | How it shows today | What would fix it | Issue |
|---|---|---|---|
| A login on one phone ends the app's session on another | The backend takes every phone with the app for the same device. The plan's login phase waits for the repair | An id for each phone, kept with the session in the backend | [B#49]; B3 in the plan |
| The backend can't send notifications to the app | It sends them only to browsers. The one for a login doesn't say from which device or where | What the two issues ask for, before the phase for notifications | [B#50], [B#51]; B1 and B2 in the plan |
| Nobody can install the release | v1.0 offers files that aren't signed | Remove it. Sign, and run `apksigner verify` in CI | None; signing is in the plan |
| The new way to release has never been tried | Only a version tag publishes now, and none has been pushed since. v1.0 still has its old files, with leftovers from earlier names. The action that publishes is an old version | Update the action, sign the files, then push a first tag | None |
| CI checks little | The lint job is empty, and the only test is 2 + 2. No time limit. Every job may change the repository | Android's linter now, tests with the first code, and a few lines for the rest | None; the first two are in the plan |
| Plain HTTP in the test build won't work | The setting is where Android doesn't read it | A file in `src/debug` | None |
| Backups | Switched on, with empty rules. The plan keeps out only the phone's id | Leave the login out too | None |
| Missing from the plan | Eight questions without a default, the app's previous version, a smaller phone, and how to tell which way of delivery needs an address | Settle them before the phases that need them | None |
| Old versions | Kotlin 2.0.21 and libraries of November 2025 | Update everything before the first code | None |
| Designs that no longer count | 14,447 lines, with boxes ticked for things that don't exist. The shop frontend has copies | Say at the top of each that the plan replaces it, or delete them | None |
| The mock-up can't be opened from the repository | It needs a file that isn't there | Add the file, or pictures of the 24 screens | None |
| Required checks can't be switched on | A private repository on the free plan | Make it public, or merge on green by habit | None |

**Limits of this scan.** Only this repository was scanned. With so little code there is hardly
anything to learn yet about Kotlin or Compose. The app was built, linted and tested here, but not
started on a phone. The old designs were searched, not read line by line. That all phones count as
one was tried with the backend's own code for reading the name, and not on a running server. GitHub
has no CI runs from 2025, so what happened in CI then comes from the commits and the release.

---

# Adding a project

1. Scan its issues (open and closed), pull requests, commit messages, failed CI runs, and the code
   as it is now.
2. Add a row to [Sources](#sources) with a new letter, and use that letter in the evidence links.
   Their addresses are at the end of this file.
3. **If the lesson is already here, add the new evidence to it.** A lesson seen in two projects is
   worth more than two entries. Correct the wording if the new case shows it was too narrow or
   wrong.
4. If it is new, put it in Part 1 when it holds for any project, else under its language, tool or
   platform. Add a section when there is something to put in it.
5. Only add what really happened, with a link. Mark anything else *Precaution*.
6. Add the project's own table to [Part 3](#part-3-what-each-project-still-gets-wrong), and its
   letter to each **Still happening**. When you scan a project again, update its date, remove what
   is fixed there, and take its letter off those entries.
7. See which of the earlier lessons the new project repeated, and update [that
   table](#what-the-projects-took-from-each-other).

<!-- Evidence links. Add the new ones here when you add a project. -->

[D#1]: https://github.com/conectionist/romanian_whist_desktop/pull/1
[D#2]: https://github.com/conectionist/romanian_whist_desktop/pull/2
[D#4]: https://github.com/conectionist/romanian_whist_desktop/pull/4
[D#5]: https://github.com/conectionist/romanian_whist_desktop/pull/5
[D#6]: https://github.com/conectionist/romanian_whist_desktop/pull/6
[D#7]: https://github.com/conectionist/romanian_whist_desktop/pull/7
[D#9]: https://github.com/conectionist/romanian_whist_desktop/pull/9
[D#10]: https://github.com/conectionist/romanian_whist_desktop/pull/10
[D#11]: https://github.com/conectionist/romanian_whist_desktop/pull/11
[D#12]: https://github.com/conectionist/romanian_whist_desktop/pull/12
[D#13]: https://github.com/conectionist/romanian_whist_desktop/pull/13
[D#14]: https://github.com/conectionist/romanian_whist_desktop/pull/14
[D#15]: https://github.com/conectionist/romanian_whist_desktop/pull/15
[D#16]: https://github.com/conectionist/romanian_whist_desktop/pull/16
[D#17]: https://github.com/conectionist/romanian_whist_desktop/pull/17
[D#18]: https://github.com/conectionist/romanian_whist_desktop/pull/18
[D#19]: https://github.com/conectionist/romanian_whist_desktop/pull/19
[D#20]: https://github.com/conectionist/romanian_whist_desktop/pull/20
[D#21]: https://github.com/conectionist/romanian_whist_desktop/pull/21
[D#22]: https://github.com/conectionist/romanian_whist_desktop/pull/22
[D#23]: https://github.com/conectionist/romanian_whist_desktop/pull/23
[D#24]: https://github.com/conectionist/romanian_whist_desktop/pull/24
[D#25]: https://github.com/conectionist/romanian_whist_desktop/pull/25
[D#26]: https://github.com/conectionist/romanian_whist_desktop/pull/26
[D#27]: https://github.com/conectionist/romanian_whist_desktop/pull/27
[D#28]: https://github.com/conectionist/romanian_whist_desktop/pull/28
[D#29]: https://github.com/conectionist/romanian_whist_desktop/pull/29
[D#30]: https://github.com/conectionist/romanian_whist_desktop/pull/30
[D#31]: https://github.com/conectionist/romanian_whist_desktop/pull/31
[D#32]: https://github.com/conectionist/romanian_whist_desktop/pull/32
[D#33]: https://github.com/conectionist/romanian_whist_desktop/pull/33
[D#34]: https://github.com/conectionist/romanian_whist_desktop/pull/34
[D#35]: https://github.com/conectionist/romanian_whist_desktop/pull/35
[D#36]: https://github.com/conectionist/romanian_whist_desktop/pull/36
[D#37]: https://github.com/conectionist/romanian_whist_desktop/pull/37
[D#38]: https://github.com/conectionist/romanian_whist_desktop/pull/38
[D#39]: https://github.com/conectionist/romanian_whist_desktop/pull/39
[D#40]: https://github.com/conectionist/romanian_whist_desktop/pull/40
[D#42]: https://github.com/conectionist/romanian_whist_desktop/pull/42
[D#43]: https://github.com/conectionist/romanian_whist_desktop/pull/43
[D#44]: https://github.com/conectionist/romanian_whist_desktop/pull/44
[D#45]: https://github.com/conectionist/romanian_whist_desktop/pull/45
[D#46]: https://github.com/conectionist/romanian_whist_desktop/pull/46
[D#47]: https://github.com/conectionist/romanian_whist_desktop/pull/47
[D#48]: https://github.com/conectionist/romanian_whist_desktop/issues/48
[D#49]: https://github.com/conectionist/romanian_whist_desktop/pull/49
[D#50]: https://github.com/conectionist/romanian_whist_desktop/issues/50
[D#51]: https://github.com/conectionist/romanian_whist_desktop/issues/51
[D#52]: https://github.com/conectionist/romanian_whist_desktop/issues/52
[D#54]: https://github.com/conectionist/romanian_whist_desktop/pull/54
[D#55]: https://github.com/conectionist/romanian_whist_desktop/pull/55
[D#56]: https://github.com/conectionist/romanian_whist_desktop/pull/56
[D#57]: https://github.com/conectionist/romanian_whist_desktop/issues/57
[D#58]: https://github.com/conectionist/romanian_whist_desktop/issues/58
[D#59]: https://github.com/conectionist/romanian_whist_desktop/issues/59
[D#60]: https://github.com/conectionist/romanian_whist_desktop/pull/60
[D#62]: https://github.com/conectionist/romanian_whist_desktop/pull/62
[D#63]: https://github.com/conectionist/romanian_whist_desktop/pull/63
[D#64]: https://github.com/conectionist/romanian_whist_desktop/issues/64
[D#65]: https://github.com/conectionist/romanian_whist_desktop/pull/65
[D#66]: https://github.com/conectionist/romanian_whist_desktop/pull/66
[D#68]: https://github.com/conectionist/romanian_whist_desktop/pull/68
[D#70]: https://github.com/conectionist/romanian_whist_desktop/issues/70
[D#71]: https://github.com/conectionist/romanian_whist_desktop/issues/71
[D#83]: https://github.com/conectionist/romanian_whist_desktop/pull/83
[D#84]: https://github.com/conectionist/romanian_whist_desktop/pull/84
[D#85]: https://github.com/conectionist/romanian_whist_desktop/pull/85
[D#88]: https://github.com/conectionist/romanian_whist_desktop/pull/88
[D#89]: https://github.com/conectionist/romanian_whist_desktop/pull/89
[D#90]: https://github.com/conectionist/romanian_whist_desktop/pull/90
[D#92]: https://github.com/conectionist/romanian_whist_desktop/pull/92
[D#93]: https://github.com/conectionist/romanian_whist_desktop/pull/93
[D#94]: https://github.com/conectionist/romanian_whist_desktop/pull/94
[D#95]: https://github.com/conectionist/romanian_whist_desktop/pull/95
[D#96]: https://github.com/conectionist/romanian_whist_desktop/issues/96
[D#98]: https://github.com/conectionist/romanian_whist_desktop/issues/98
[D#99]: https://github.com/conectionist/romanian_whist_desktop/issues/99
[D#102]: https://github.com/conectionist/romanian_whist_desktop/issues/102
[D#107]: https://github.com/conectionist/romanian_whist_desktop/pull/107
[D#108]: https://github.com/conectionist/romanian_whist_desktop/issues/108
[D#109]: https://github.com/conectionist/romanian_whist_desktop/issues/109
[D#111]: https://github.com/conectionist/romanian_whist_desktop/pull/111
[D#112]: https://github.com/conectionist/romanian_whist_desktop/pull/112
[D#113]: https://github.com/conectionist/romanian_whist_desktop/issues/113
[D#115]: https://github.com/conectionist/romanian_whist_desktop/pull/115
[D#116]: https://github.com/conectionist/romanian_whist_desktop/pull/116
[D#118]: https://github.com/conectionist/romanian_whist_desktop/pull/118
[D#119]: https://github.com/conectionist/romanian_whist_desktop/pull/119
[D#120]: https://github.com/conectionist/romanian_whist_desktop/pull/120
[D#127]: https://github.com/conectionist/romanian_whist_desktop/pull/127
[D#128]: https://github.com/conectionist/romanian_whist_desktop/pull/128
[D#129]: https://github.com/conectionist/romanian_whist_desktop/pull/129
[D#130]: https://github.com/conectionist/romanian_whist_desktop/issues/130
[D#132]: https://github.com/conectionist/romanian_whist_desktop/pull/132
[D#134]: https://github.com/conectionist/romanian_whist_desktop/pull/134
[D#136]: https://github.com/conectionist/romanian_whist_desktop/issues/136
[D#142]: https://github.com/conectionist/romanian_whist_desktop/issues/142
[D#146]: https://github.com/conectionist/romanian_whist_desktop/pull/146
[D#148]: https://github.com/conectionist/romanian_whist_desktop/pull/148
[D#149]: https://github.com/conectionist/romanian_whist_desktop/issues/149
[D#150]: https://github.com/conectionist/romanian_whist_desktop/pull/150
[D#151]: https://github.com/conectionist/romanian_whist_desktop/pull/151
[D#152]: https://github.com/conectionist/romanian_whist_desktop/issues/152
[D#153]: https://github.com/conectionist/romanian_whist_desktop/issues/153
[D#154]: https://github.com/conectionist/romanian_whist_desktop/issues/154
[D#155]: https://github.com/conectionist/romanian_whist_desktop/issues/155
[D#156]: https://github.com/conectionist/romanian_whist_desktop/issues/156
[D#157]: https://github.com/conectionist/romanian_whist_desktop/issues/157
[D#158]: https://github.com/conectionist/romanian_whist_desktop/issues/158
[D#159]: https://github.com/conectionist/romanian_whist_desktop/issues/159
[D#160]: https://github.com/conectionist/romanian_whist_desktop/issues/160
[D#161]: https://github.com/conectionist/romanian_whist_desktop/issues/161
[D#162]: https://github.com/conectionist/romanian_whist_desktop/issues/162
[D#163]: https://github.com/conectionist/romanian_whist_desktop/issues/163
[D#164]: https://github.com/conectionist/romanian_whist_desktop/issues/164
[D#165]: https://github.com/conectionist/romanian_whist_desktop/issues/165
[D#167]: https://github.com/conectionist/romanian_whist_desktop/pull/167
[D#169]: https://github.com/conectionist/romanian_whist_desktop/pull/169
[D#170]: https://github.com/conectionist/romanian_whist_desktop/pull/170
[D#172]: https://github.com/conectionist/romanian_whist_desktop/pull/172
[D#173]: https://github.com/conectionist/romanian_whist_desktop/pull/173
[D#174]: https://github.com/conectionist/romanian_whist_desktop/pull/174
[D#176]: https://github.com/conectionist/romanian_whist_desktop/pull/176
[D#177]: https://github.com/conectionist/romanian_whist_desktop/pull/177
[D#178]: https://github.com/conectionist/romanian_whist_desktop/pull/178
[D#179]: https://github.com/conectionist/romanian_whist_desktop/pull/179
[D#180]: https://github.com/conectionist/romanian_whist_desktop/issues/180
[D#181]: https://github.com/conectionist/romanian_whist_desktop/pull/181
[D#182]: https://github.com/conectionist/romanian_whist_desktop/pull/182
[D#184]: https://github.com/conectionist/romanian_whist_desktop/pull/184
[D#185]: https://github.com/conectionist/romanian_whist_desktop/pull/185
[D#186]: https://github.com/conectionist/romanian_whist_desktop/pull/186
[D#187]: https://github.com/conectionist/romanian_whist_desktop/pull/187
[D#188]: https://github.com/conectionist/romanian_whist_desktop/pull/188
[D#190]: https://github.com/conectionist/romanian_whist_desktop/issues/190
[D#191]: https://github.com/conectionist/romanian_whist_desktop/pull/191
[D#192]: https://github.com/conectionist/romanian_whist_desktop/issues/192
[D#193]: https://github.com/conectionist/romanian_whist_desktop/pull/193
[D#195]: https://github.com/conectionist/romanian_whist_desktop/pull/195
[D#197]: https://github.com/conectionist/romanian_whist_desktop/pull/197
[D#200]: https://github.com/conectionist/romanian_whist_desktop/pull/200
[D#201]: https://github.com/conectionist/romanian_whist_desktop/pull/201
[D@126f5d4]: https://github.com/conectionist/romanian_whist_desktop/commit/126f5d4
[D@18806b9]: https://github.com/conectionist/romanian_whist_desktop/commit/18806b9
[D@5c218f5]: https://github.com/conectionist/romanian_whist_desktop/commit/5c218f5
[D@5ea75df]: https://github.com/conectionist/romanian_whist_desktop/commit/5ea75df
[D@6924bf9]: https://github.com/conectionist/romanian_whist_desktop/commit/6924bf9
[D@86a3f1d]: https://github.com/conectionist/romanian_whist_desktop/commit/86a3f1d
[D@8bdad451]: https://github.com/conectionist/romanian_whist_desktop/commit/8bdad451
[D@941906b]: https://github.com/conectionist/romanian_whist_desktop/commit/941906b
[D@a9ac09d]: https://github.com/conectionist/romanian_whist_desktop/commit/a9ac09d
[D@af445ba]: https://github.com/conectionist/romanian_whist_desktop/commit/af445ba
[D@b6f11a3]: https://github.com/conectionist/romanian_whist_desktop/commit/b6f11a3
[D@d3303a7]: https://github.com/conectionist/romanian_whist_desktop/commit/d3303a7
[D@dfed5ee0]: https://github.com/conectionist/romanian_whist_desktop/commit/dfed5ee0
[D@e948b5f8]: https://github.com/conectionist/romanian_whist_desktop/commit/e948b5f8
[D@f33344d]: https://github.com/conectionist/romanian_whist_desktop/commit/f33344d
[W#1]: https://github.com/conectionist/romanian_whist_web/pull/1
[W#2]: https://github.com/conectionist/romanian_whist_web/pull/2
[W#3]: https://github.com/conectionist/romanian_whist_web/pull/3
[W#5]: https://github.com/conectionist/romanian_whist_web/pull/5
[W#6]: https://github.com/conectionist/romanian_whist_web/pull/6
[W#7]: https://github.com/conectionist/romanian_whist_web/pull/7
[W#8]: https://github.com/conectionist/romanian_whist_web/pull/8
[W#9]: https://github.com/conectionist/romanian_whist_web/pull/9
[W#11]: https://github.com/conectionist/romanian_whist_web/pull/11
[W#12]: https://github.com/conectionist/romanian_whist_web/pull/12
[W#13]: https://github.com/conectionist/romanian_whist_web/pull/13
[W#14]: https://github.com/conectionist/romanian_whist_web/issues/14
[W#15]: https://github.com/conectionist/romanian_whist_web/issues/15
[W#16]: https://github.com/conectionist/romanian_whist_web/pull/16
[W#17]: https://github.com/conectionist/romanian_whist_web/pull/17
[W#18]: https://github.com/conectionist/romanian_whist_web/issues/18
[W#19]: https://github.com/conectionist/romanian_whist_web/issues/19
[W#21]: https://github.com/conectionist/romanian_whist_web/pull/21
[W#23]: https://github.com/conectionist/romanian_whist_web/pull/23
[W#24]: https://github.com/conectionist/romanian_whist_web/issues/24
[W#25]: https://github.com/conectionist/romanian_whist_web/issues/25
[W#26]: https://github.com/conectionist/romanian_whist_web/pull/26
[W#27]: https://github.com/conectionist/romanian_whist_web/pull/27
[W#28]: https://github.com/conectionist/romanian_whist_web/pull/28
[W#29]: https://github.com/conectionist/romanian_whist_web/issues/29
[W#30]: https://github.com/conectionist/romanian_whist_web/pull/30
[W#35]: https://github.com/conectionist/romanian_whist_web/issues/35
[W#40]: https://github.com/conectionist/romanian_whist_web/issues/40
[W#43]: https://github.com/conectionist/romanian_whist_web/issues/43
[W#45]: https://github.com/conectionist/romanian_whist_web/pull/45
[W#46]: https://github.com/conectionist/romanian_whist_web/pull/46
[W#47]: https://github.com/conectionist/romanian_whist_web/pull/47
[W#48]: https://github.com/conectionist/romanian_whist_web/issues/48
[W#49]: https://github.com/conectionist/romanian_whist_web/issues/49
[W#50]: https://github.com/conectionist/romanian_whist_web/pull/50
[W#51]: https://github.com/conectionist/romanian_whist_web/pull/51
[W#52]: https://github.com/conectionist/romanian_whist_web/pull/52
[W#53]: https://github.com/conectionist/romanian_whist_web/issues/53
[W#54]: https://github.com/conectionist/romanian_whist_web/pull/54
[W#55]: https://github.com/conectionist/romanian_whist_web/pull/55
[W#56]: https://github.com/conectionist/romanian_whist_web/pull/56
[W#57]: https://github.com/conectionist/romanian_whist_web/pull/57
[W#59]: https://github.com/conectionist/romanian_whist_web/issues/59
[W#60]: https://github.com/conectionist/romanian_whist_web/pull/60
[W#61]: https://github.com/conectionist/romanian_whist_web/pull/61
[W#62]: https://github.com/conectionist/romanian_whist_web/issues/62
[W#63]: https://github.com/conectionist/romanian_whist_web/issues/63
[W#64]: https://github.com/conectionist/romanian_whist_web/pull/64
[W#65]: https://github.com/conectionist/romanian_whist_web/issues/65
[W#66]: https://github.com/conectionist/romanian_whist_web/issues/66
[W#67]: https://github.com/conectionist/romanian_whist_web/pull/67
[W#69]: https://github.com/conectionist/romanian_whist_web/pull/69
[W#71]: https://github.com/conectionist/romanian_whist_web/pull/71
[W#72]: https://github.com/conectionist/romanian_whist_web/pull/72
[W#73]: https://github.com/conectionist/romanian_whist_web/pull/73
[W#74]: https://github.com/conectionist/romanian_whist_web/pull/74
[W#76]: https://github.com/conectionist/romanian_whist_web/pull/76
[W#77]: https://github.com/conectionist/romanian_whist_web/pull/77
[W#78]: https://github.com/conectionist/romanian_whist_web/issues/78
[W#79]: https://github.com/conectionist/romanian_whist_web/pull/79
[W#80]: https://github.com/conectionist/romanian_whist_web/pull/80
[W#81]: https://github.com/conectionist/romanian_whist_web/pull/81
[W#82]: https://github.com/conectionist/romanian_whist_web/pull/82
[W#84]: https://github.com/conectionist/romanian_whist_web/pull/84
[W#85]: https://github.com/conectionist/romanian_whist_web/issues/85
[W#86]: https://github.com/conectionist/romanian_whist_web/pull/86
[W#87]: https://github.com/conectionist/romanian_whist_web/pull/87
[W#88]: https://github.com/conectionist/romanian_whist_web/pull/88
[S#2]: https://github.com/conectionist/romanian_whist_server/pull/2
[S#3]: https://github.com/conectionist/romanian_whist_server/pull/3
[S#4]: https://github.com/conectionist/romanian_whist_server/pull/4
[S#5]: https://github.com/conectionist/romanian_whist_server/pull/5
[S#6]: https://github.com/conectionist/romanian_whist_server/pull/6
[S#7]: https://github.com/conectionist/romanian_whist_server/pull/7
[S#8]: https://github.com/conectionist/romanian_whist_server/pull/8
[S#9]: https://github.com/conectionist/romanian_whist_server/pull/9
[S#11]: https://github.com/conectionist/romanian_whist_server/pull/11
[S#12]: https://github.com/conectionist/romanian_whist_server/pull/12
[S#13]: https://github.com/conectionist/romanian_whist_server/pull/13
[S#18]: https://github.com/conectionist/romanian_whist_server/pull/18
[S#19]: https://github.com/conectionist/romanian_whist_server/issues/19
[S#20]: https://github.com/conectionist/romanian_whist_server/pull/20
[S#21]: https://github.com/conectionist/romanian_whist_server/pull/21
[S#22]: https://github.com/conectionist/romanian_whist_server/pull/22
[S#23]: https://github.com/conectionist/romanian_whist_server/pull/23
[S#24]: https://github.com/conectionist/romanian_whist_server/pull/24
[S#25]: https://github.com/conectionist/romanian_whist_server/issues/25
[S#26]: https://github.com/conectionist/romanian_whist_server/pull/26
[S#27]: https://github.com/conectionist/romanian_whist_server/pull/27
[S#28]: https://github.com/conectionist/romanian_whist_server/issues/28
[S#29]: https://github.com/conectionist/romanian_whist_server/pull/29
[S#30]: https://github.com/conectionist/romanian_whist_server/pull/30
[S#31]: https://github.com/conectionist/romanian_whist_server/pull/31
[S#32]: https://github.com/conectionist/romanian_whist_server/issues/32
[S#33]: https://github.com/conectionist/romanian_whist_server/pull/33
[S#34]: https://github.com/conectionist/romanian_whist_server/issues/34
[S@8d6d942]: https://github.com/conectionist/romanian_whist_server/commit/8d6d942
[E#2]: https://github.com/conectionist/romanian_whist_engine/pull/2
[E#3]: https://github.com/conectionist/romanian_whist_engine/pull/3
[E#4]: https://github.com/conectionist/romanian_whist_engine/pull/4
[E#5]: https://github.com/conectionist/romanian_whist_engine/pull/5
[E#6]: https://github.com/conectionist/romanian_whist_engine/pull/6
[E#7]: https://github.com/conectionist/romanian_whist_engine/pull/7
[E#8]: https://github.com/conectionist/romanian_whist_engine/pull/8
[E#9]: https://github.com/conectionist/romanian_whist_engine/pull/9
[E#10]: https://github.com/conectionist/romanian_whist_engine/pull/10
[E#11]: https://github.com/conectionist/romanian_whist_engine/pull/11
[E#12]: https://github.com/conectionist/romanian_whist_engine/pull/12
[E#13]: https://github.com/conectionist/romanian_whist_engine/pull/13
[E#14]: https://github.com/conectionist/romanian_whist_engine/pull/14
[E#15]: https://github.com/conectionist/romanian_whist_engine/pull/15
[E#16]: https://github.com/conectionist/romanian_whist_engine/issues/16
[E#17]: https://github.com/conectionist/romanian_whist_engine/issues/17
[E#18]: https://github.com/conectionist/romanian_whist_engine/pull/18
[E#19]: https://github.com/conectionist/romanian_whist_engine/pull/19
[E#20]: https://github.com/conectionist/romanian_whist_engine/pull/20
[E#23]: https://github.com/conectionist/romanian_whist_engine/pull/23
[E#26]: https://github.com/conectionist/romanian_whist_engine/pull/26
[E#28]: https://github.com/conectionist/romanian_whist_engine/issues/28
[E#29]: https://github.com/conectionist/romanian_whist_engine/issues/29
[E#32]: https://github.com/conectionist/romanian_whist_engine/pull/32
[E#33]: https://github.com/conectionist/romanian_whist_engine/pull/33
[E#34]: https://github.com/conectionist/romanian_whist_engine/pull/34
[E#35]: https://github.com/conectionist/romanian_whist_engine/pull/35
[E#36]: https://github.com/conectionist/romanian_whist_engine/issues/36
[E#37]: https://github.com/conectionist/romanian_whist_engine/pull/37
[E#38]: https://github.com/conectionist/romanian_whist_engine/pull/38
[E#39]: https://github.com/conectionist/romanian_whist_engine/pull/39
[E#40]: https://github.com/conectionist/romanian_whist_engine/pull/40
[E#41]: https://github.com/conectionist/romanian_whist_engine/pull/41
[E#42]: https://github.com/conectionist/romanian_whist_engine/issues/42
[E#43]: https://github.com/conectionist/romanian_whist_engine/pull/43
[E#44]: https://github.com/conectionist/romanian_whist_engine/pull/44
[E#46]: https://github.com/conectionist/romanian_whist_engine/issues/46
[E#48]: https://github.com/conectionist/romanian_whist_engine/pull/48
[E#49]: https://github.com/conectionist/romanian_whist_engine/pull/49
[E#51]: https://github.com/conectionist/romanian_whist_engine/issues/51
[E#52]: https://github.com/conectionist/romanian_whist_engine/issues/52
[E#53]: https://github.com/conectionist/romanian_whist_engine/issues/53
[E#55]: https://github.com/conectionist/romanian_whist_engine/issues/55
[E#56]: https://github.com/conectionist/romanian_whist_engine/issues/56
[E#58]: https://github.com/conectionist/romanian_whist_engine/pull/58
[E#59]: https://github.com/conectionist/romanian_whist_engine/issues/59
[E#61]: https://github.com/conectionist/romanian_whist_engine/pull/61
[E#62]: https://github.com/conectionist/romanian_whist_engine/issues/62
[E#63]: https://github.com/conectionist/romanian_whist_engine/pull/63
[E#64]: https://github.com/conectionist/romanian_whist_engine/pull/64
[E#65]: https://github.com/conectionist/romanian_whist_engine/pull/65
[E#66]: https://github.com/conectionist/romanian_whist_engine/issues/66
[E#67]: https://github.com/conectionist/romanian_whist_engine/pull/67
[E#68]: https://github.com/conectionist/romanian_whist_engine/pull/68
[E#69]: https://github.com/conectionist/romanian_whist_engine/pull/69
[E#70]: https://github.com/conectionist/romanian_whist_engine/pull/70
[E#71]: https://github.com/conectionist/romanian_whist_engine/issues/71
[E#72]: https://github.com/conectionist/romanian_whist_engine/issues/72
[E#73]: https://github.com/conectionist/romanian_whist_engine/issues/73
[E#74]: https://github.com/conectionist/romanian_whist_engine/pull/74
[E#75]: https://github.com/conectionist/romanian_whist_engine/pull/75
[E#76]: https://github.com/conectionist/romanian_whist_engine/pull/76
[E#77]: https://github.com/conectionist/romanian_whist_engine/pull/77
[E#78]: https://github.com/conectionist/romanian_whist_engine/pull/78
[E#79]: https://github.com/conectionist/romanian_whist_engine/pull/79
[E#81]: https://github.com/conectionist/romanian_whist_engine/issues/81
[E#82]: https://github.com/conectionist/romanian_whist_engine/pull/82
[E#83]: https://github.com/conectionist/romanian_whist_engine/pull/83
[E#84]: https://github.com/conectionist/romanian_whist_engine/pull/84
[E#85]: https://github.com/conectionist/romanian_whist_engine/pull/85
[E#86]: https://github.com/conectionist/romanian_whist_engine/issues/86
[E#90]: https://github.com/conectionist/romanian_whist_engine/issues/90
[E#91]: https://github.com/conectionist/romanian_whist_engine/pull/91
[E#92]: https://github.com/conectionist/romanian_whist_engine/issues/92
[E#93]: https://github.com/conectionist/romanian_whist_engine/pull/93
[E#94]: https://github.com/conectionist/romanian_whist_engine/pull/94
[E#95]: https://github.com/conectionist/romanian_whist_engine/pull/95
[E#97]: https://github.com/conectionist/romanian_whist_engine/pull/97
[E#98]: https://github.com/conectionist/romanian_whist_engine/pull/98
[E#99]: https://github.com/conectionist/romanian_whist_engine/pull/99
[E@0fa32ff]: https://github.com/conectionist/romanian_whist_engine/commit/0fa32ff
[E@1270b8a]: https://github.com/conectionist/romanian_whist_engine/commit/1270b8a
[E@77d0af5]: https://github.com/conectionist/romanian_whist_engine/commit/77d0af5
[E@899ffc9]: https://github.com/conectionist/romanian_whist_engine/commit/899ffc9
[E@9f0c486]: https://github.com/conectionist/romanian_whist_engine/commit/9f0c486
[E@c5c06d6]: https://github.com/conectionist/romanian_whist_engine/commit/c5c06d6
[E@cef69bc]: https://github.com/conectionist/romanian_whist_engine/commit/cef69bc
[T#1]: https://github.com/conectionist/romanian_whist_terminal/pull/1
[T#3]: https://github.com/conectionist/romanian_whist_terminal/pull/3
[T#4]: https://github.com/conectionist/romanian_whist_terminal/pull/4
[T#6]: https://github.com/conectionist/romanian_whist_terminal/pull/6
[T#7]: https://github.com/conectionist/romanian_whist_terminal/pull/7
[T#8]: https://github.com/conectionist/romanian_whist_terminal/pull/8
[T#9]: https://github.com/conectionist/romanian_whist_terminal/pull/9
[T#11]: https://github.com/conectionist/romanian_whist_terminal/pull/11
[T#12]: https://github.com/conectionist/romanian_whist_terminal/pull/12
[T#14]: https://github.com/conectionist/romanian_whist_terminal/pull/14
[T#15]: https://github.com/conectionist/romanian_whist_terminal/pull/15
[T#16]: https://github.com/conectionist/romanian_whist_terminal/pull/16
[T#17]: https://github.com/conectionist/romanian_whist_terminal/pull/17
[T#18]: https://github.com/conectionist/romanian_whist_terminal/pull/18
[T#19]: https://github.com/conectionist/romanian_whist_terminal/issues/19
[T#20]: https://github.com/conectionist/romanian_whist_terminal/pull/20
[T#21]: https://github.com/conectionist/romanian_whist_terminal/pull/21
[T#22]: https://github.com/conectionist/romanian_whist_terminal/pull/22
[T#23]: https://github.com/conectionist/romanian_whist_terminal/pull/23
[T#24]: https://github.com/conectionist/romanian_whist_terminal/pull/24
[T#25]: https://github.com/conectionist/romanian_whist_terminal/issues/25
[T#26]: https://github.com/conectionist/romanian_whist_terminal/pull/26
[T#27]: https://github.com/conectionist/romanian_whist_terminal/pull/27
[T#28]: https://github.com/conectionist/romanian_whist_terminal/pull/28
[T#31]: https://github.com/conectionist/romanian_whist_terminal/pull/31
[T#32]: https://github.com/conectionist/romanian_whist_terminal/issues/32
[T#33]: https://github.com/conectionist/romanian_whist_terminal/pull/33
[T#34]: https://github.com/conectionist/romanian_whist_terminal/pull/34
[T#35]: https://github.com/conectionist/romanian_whist_terminal/issues/35
[T#36]: https://github.com/conectionist/romanian_whist_terminal/pull/36
[T#37]: https://github.com/conectionist/romanian_whist_terminal/issues/37
[T#38]: https://github.com/conectionist/romanian_whist_terminal/pull/38
[T#39]: https://github.com/conectionist/romanian_whist_terminal/issues/39
[T#40]: https://github.com/conectionist/romanian_whist_terminal/pull/40
[T#41]: https://github.com/conectionist/romanian_whist_terminal/issues/41
[T#42]: https://github.com/conectionist/romanian_whist_terminal/pull/42
[T#43]: https://github.com/conectionist/romanian_whist_terminal/pull/43
[T#46]: https://github.com/conectionist/romanian_whist_terminal/issues/46
[T#47]: https://github.com/conectionist/romanian_whist_terminal/pull/47
[T#48]: https://github.com/conectionist/romanian_whist_terminal/issues/48
[T#49]: https://github.com/conectionist/romanian_whist_terminal/pull/49
[T#50]: https://github.com/conectionist/romanian_whist_terminal/issues/50
[T#51]: https://github.com/conectionist/romanian_whist_terminal/pull/51
[T#52]: https://github.com/conectionist/romanian_whist_terminal/pull/52
[T#55]: https://github.com/conectionist/romanian_whist_terminal/issues/55
[T#56]: https://github.com/conectionist/romanian_whist_terminal/pull/56
[T#57]: https://github.com/conectionist/romanian_whist_terminal/pull/57
[T@0910fc1]: https://github.com/conectionist/romanian_whist_terminal/commit/0910fc1
[T@20c693a]: https://github.com/conectionist/romanian_whist_terminal/commit/20c693a
[T@350a333]: https://github.com/conectionist/romanian_whist_terminal/commit/350a333
[T@44da14a]: https://github.com/conectionist/romanian_whist_terminal/commit/44da14a
[T@46394ef]: https://github.com/conectionist/romanian_whist_terminal/commit/46394ef
[T@52f227e]: https://github.com/conectionist/romanian_whist_terminal/commit/52f227e
[T@554f294]: https://github.com/conectionist/romanian_whist_terminal/commit/554f294
[T@5a9e9b0]: https://github.com/conectionist/romanian_whist_terminal/commit/5a9e9b0
[T@61525a3]: https://github.com/conectionist/romanian_whist_terminal/commit/61525a3
[T@7c6d85a]: https://github.com/conectionist/romanian_whist_terminal/commit/7c6d85a
[T@8edbe15]: https://github.com/conectionist/romanian_whist_terminal/commit/8edbe15
[T@9e78ddb]: https://github.com/conectionist/romanian_whist_terminal/commit/9e78ddb
[T@b9403cb]: https://github.com/conectionist/romanian_whist_terminal/commit/b9403cb
[T@d10c34d]: https://github.com/conectionist/romanian_whist_terminal/commit/d10c34d
[T@de1fe98]: https://github.com/conectionist/romanian_whist_terminal/commit/de1fe98
[A#1]: https://github.com/conectionist/romanian_whist_android/pull/1
[A#2]: https://github.com/conectionist/romanian_whist_android/pull/2
[A#3]: https://github.com/conectionist/romanian_whist_android/pull/3
[A#4]: https://github.com/conectionist/romanian_whist_android/pull/4
[A#5]: https://github.com/conectionist/romanian_whist_android/pull/5
[A#6]: https://github.com/conectionist/romanian_whist_android/pull/6
[A@5cd52fa]: https://github.com/conectionist/romanian_whist_android/commit/5cd52fa
[A@7974274]: https://github.com/conectionist/romanian_whist_android/commit/7974274
[A@8f1e990]: https://github.com/conectionist/romanian_whist_android/commit/8f1e990
[A@fa6f30e]: https://github.com/conectionist/romanian_whist_android/commit/fa6f30e
[H#1]: https://github.com/conectionist/romanian_whist_site/pull/1
[H#2]: https://github.com/conectionist/romanian_whist_site/pull/2
[H#3]: https://github.com/conectionist/romanian_whist_site/pull/3
[H#4]: https://github.com/conectionist/romanian_whist_site/pull/4
[H#5]: https://github.com/conectionist/romanian_whist_site/pull/5
[H#6]: https://github.com/conectionist/romanian_whist_site/pull/6
[H#7]: https://github.com/conectionist/romanian_whist_site/pull/7
[H#8]: https://github.com/conectionist/romanian_whist_site/pull/8
[H#9]: https://github.com/conectionist/romanian_whist_site/pull/9
[H#10]: https://github.com/conectionist/romanian_whist_site/pull/10
[H#11]: https://github.com/conectionist/romanian_whist_site/issues/11
[H#12]: https://github.com/conectionist/romanian_whist_site/pull/12
[H#13]: https://github.com/conectionist/romanian_whist_site/pull/13
[H#16]: https://github.com/conectionist/romanian_whist_site/pull/16
[H#17]: https://github.com/conectionist/romanian_whist_site/pull/17
[H#18]: https://github.com/conectionist/romanian_whist_site/pull/18
[H#19]: https://github.com/conectionist/romanian_whist_site/pull/19
[H#20]: https://github.com/conectionist/romanian_whist_site/pull/20
[H#21]: https://github.com/conectionist/romanian_whist_site/pull/21
[H@1ddc119]: https://github.com/conectionist/romanian_whist_site/commit/1ddc119
[H@21d616e]: https://github.com/conectionist/romanian_whist_site/commit/21d616e
[H@29b5726]: https://github.com/conectionist/romanian_whist_site/commit/29b5726
[H@2e1f493]: https://github.com/conectionist/romanian_whist_site/commit/2e1f493
[H@3693dc4]: https://github.com/conectionist/romanian_whist_site/commit/3693dc4
[H@3780a85]: https://github.com/conectionist/romanian_whist_site/commit/3780a85
[H@37e4134]: https://github.com/conectionist/romanian_whist_site/commit/37e4134
[H@41f4f3b]: https://github.com/conectionist/romanian_whist_site/commit/41f4f3b
[H@4707ae0]: https://github.com/conectionist/romanian_whist_site/commit/4707ae0
[H@4b15807]: https://github.com/conectionist/romanian_whist_site/commit/4b15807
[H@4b83b8c]: https://github.com/conectionist/romanian_whist_site/commit/4b83b8c
[H@50b5c31]: https://github.com/conectionist/romanian_whist_site/commit/50b5c31
[H@5b767fb]: https://github.com/conectionist/romanian_whist_site/commit/5b767fb
[H@5f4c12f]: https://github.com/conectionist/romanian_whist_site/commit/5f4c12f
[H@6d56e7f]: https://github.com/conectionist/romanian_whist_site/commit/6d56e7f
[H@73f1cf9]: https://github.com/conectionist/romanian_whist_site/commit/73f1cf9
[H@75719f8]: https://github.com/conectionist/romanian_whist_site/commit/75719f8
[H@764fe37]: https://github.com/conectionist/romanian_whist_site/commit/764fe37
[H@7ad3338]: https://github.com/conectionist/romanian_whist_site/commit/7ad3338
[H@7fb278e]: https://github.com/conectionist/romanian_whist_site/commit/7fb278e
[H@80394a0]: https://github.com/conectionist/romanian_whist_site/commit/80394a0
[H@8297c43]: https://github.com/conectionist/romanian_whist_site/commit/8297c43
[H@88e9d16]: https://github.com/conectionist/romanian_whist_site/commit/88e9d16
[H@93ed51d]: https://github.com/conectionist/romanian_whist_site/commit/93ed51d
[H@9902796]: https://github.com/conectionist/romanian_whist_site/commit/9902796
[H@9a25b21]: https://github.com/conectionist/romanian_whist_site/commit/9a25b21
[H@9b57ffc]: https://github.com/conectionist/romanian_whist_site/commit/9b57ffc
[H@a26323f]: https://github.com/conectionist/romanian_whist_site/commit/a26323f
[H@a304204]: https://github.com/conectionist/romanian_whist_site/commit/a304204
[H@a777d0d]: https://github.com/conectionist/romanian_whist_site/commit/a777d0d
[H@ae44f48]: https://github.com/conectionist/romanian_whist_site/commit/ae44f48
[H@b0d5866]: https://github.com/conectionist/romanian_whist_site/commit/b0d5866
[H@c420e21]: https://github.com/conectionist/romanian_whist_site/commit/c420e21
[H@c5ee44a]: https://github.com/conectionist/romanian_whist_site/commit/c5ee44a
[H@c82ff80]: https://github.com/conectionist/romanian_whist_site/commit/c82ff80
[H@c8313b5]: https://github.com/conectionist/romanian_whist_site/commit/c8313b5
[H@d4a3adc]: https://github.com/conectionist/romanian_whist_site/commit/d4a3adc
[H@d759dac]: https://github.com/conectionist/romanian_whist_site/commit/d759dac
[H@d8766de]: https://github.com/conectionist/romanian_whist_site/commit/d8766de
[H@d88f6a0]: https://github.com/conectionist/romanian_whist_site/commit/d88f6a0
[H@dd1ff9b]: https://github.com/conectionist/romanian_whist_site/commit/dd1ff9b
[H@dda8590]: https://github.com/conectionist/romanian_whist_site/commit/dda8590
[H@ea13c39]: https://github.com/conectionist/romanian_whist_site/commit/ea13c39
[B#3]: https://github.com/conectionist/online_shop_business_backend/pull/3
[B#13]: https://github.com/conectionist/online_shop_business_backend/pull/13
[B#14]: https://github.com/conectionist/online_shop_business_backend/pull/14
[B#15]: https://github.com/conectionist/online_shop_business_backend/pull/15
[B#29]: https://github.com/conectionist/online_shop_business_backend/pull/29
[B#32]: https://github.com/conectionist/online_shop_business_backend/pull/32
[B#35]: https://github.com/conectionist/online_shop_business_backend/pull/35
[B#36]: https://github.com/conectionist/online_shop_business_backend/issues/36
[B#40]: https://github.com/conectionist/online_shop_business_backend/pull/40
[B#41]: https://github.com/conectionist/online_shop_business_backend/issues/41
[B#42]: https://github.com/conectionist/online_shop_business_backend/issues/42
[B#43]: https://github.com/conectionist/online_shop_business_backend/issues/43
[B#45]: https://github.com/conectionist/online_shop_business_backend/pull/45
[B#46]: https://github.com/conectionist/online_shop_business_backend/issues/46
[B#47]: https://github.com/conectionist/online_shop_business_backend/pull/47
[B#48]: https://github.com/conectionist/online_shop_business_backend/pull/48
[B#49]: https://github.com/conectionist/online_shop_business_backend/issues/49
[B#50]: https://github.com/conectionist/online_shop_business_backend/issues/50
[B#51]: https://github.com/conectionist/online_shop_business_backend/issues/51
[B@020095b]: https://github.com/conectionist/online_shop_business_backend/commit/020095b
[B@02807d0]: https://github.com/conectionist/online_shop_business_backend/commit/02807d0
[B@061f6a9]: https://github.com/conectionist/online_shop_business_backend/commit/061f6a9
[B@07b8997]: https://github.com/conectionist/online_shop_business_backend/commit/07b8997
[B@097e828]: https://github.com/conectionist/online_shop_business_backend/commit/097e828
[B@09b7fc5]: https://github.com/conectionist/online_shop_business_backend/commit/09b7fc5
[B@0e175a0]: https://github.com/conectionist/online_shop_business_backend/commit/0e175a0
[B@1963772]: https://github.com/conectionist/online_shop_business_backend/commit/1963772
[B@26773cd]: https://github.com/conectionist/online_shop_business_backend/commit/26773cd
[B@28e0dea]: https://github.com/conectionist/online_shop_business_backend/commit/28e0dea
[B@2c1bba4]: https://github.com/conectionist/online_shop_business_backend/commit/2c1bba4
[B@2ef5776]: https://github.com/conectionist/online_shop_business_backend/commit/2ef5776
[B@369a49e]: https://github.com/conectionist/online_shop_business_backend/commit/369a49e
[B@4a3430e]: https://github.com/conectionist/online_shop_business_backend/commit/4a3430e
[B@4c584de]: https://github.com/conectionist/online_shop_business_backend/commit/4c584de
[B@4c7e94c]: https://github.com/conectionist/online_shop_business_backend/commit/4c7e94c
[B@4d0cbb1]: https://github.com/conectionist/online_shop_business_backend/commit/4d0cbb1
[B@4db69b7]: https://github.com/conectionist/online_shop_business_backend/commit/4db69b7
[B@598075d]: https://github.com/conectionist/online_shop_business_backend/commit/598075d
[B@692364d]: https://github.com/conectionist/online_shop_business_backend/commit/692364d
[B@7980cb8]: https://github.com/conectionist/online_shop_business_backend/commit/7980cb8
[B@7c1489f]: https://github.com/conectionist/online_shop_business_backend/commit/7c1489f
[B@7e33c80]: https://github.com/conectionist/online_shop_business_backend/commit/7e33c80
[B@7e455b1]: https://github.com/conectionist/online_shop_business_backend/commit/7e455b1
[B@7e85d6b]: https://github.com/conectionist/online_shop_business_backend/commit/7e85d6b
[B@81898ac]: https://github.com/conectionist/online_shop_business_backend/commit/81898ac
[B@8983c5b]: https://github.com/conectionist/online_shop_business_backend/commit/8983c5b
[B@8d54a69]: https://github.com/conectionist/online_shop_business_backend/commit/8d54a69
[B@91324f8]: https://github.com/conectionist/online_shop_business_backend/commit/91324f8
[B@97af47d]: https://github.com/conectionist/online_shop_business_backend/commit/97af47d
[B@9b090da]: https://github.com/conectionist/online_shop_business_backend/commit/9b090da
[B@a3ef914]: https://github.com/conectionist/online_shop_business_backend/commit/a3ef914
[B@a7124bc]: https://github.com/conectionist/online_shop_business_backend/commit/a7124bc
[B@a98d8f6]: https://github.com/conectionist/online_shop_business_backend/commit/a98d8f6
[B@aaaf776]: https://github.com/conectionist/online_shop_business_backend/commit/aaaf776
[B@ae30312]: https://github.com/conectionist/online_shop_business_backend/commit/ae30312
[B@b0e635f]: https://github.com/conectionist/online_shop_business_backend/commit/b0e635f
[B@b5fbb3e]: https://github.com/conectionist/online_shop_business_backend/commit/b5fbb3e
[B@b75967f]: https://github.com/conectionist/online_shop_business_backend/commit/b75967f
[B@b871bfd]: https://github.com/conectionist/online_shop_business_backend/commit/b871bfd
[B@b9ce634]: https://github.com/conectionist/online_shop_business_backend/commit/b9ce634
[B@be83529]: https://github.com/conectionist/online_shop_business_backend/commit/be83529
[B@c46e849]: https://github.com/conectionist/online_shop_business_backend/commit/c46e849
[B@c49b85d]: https://github.com/conectionist/online_shop_business_backend/commit/c49b85d
[B@c6fb41f]: https://github.com/conectionist/online_shop_business_backend/commit/c6fb41f
[B@ca88161]: https://github.com/conectionist/online_shop_business_backend/commit/ca88161
[B@d13dd3e]: https://github.com/conectionist/online_shop_business_backend/commit/d13dd3e
[B@d25d729]: https://github.com/conectionist/online_shop_business_backend/commit/d25d729
[B@d639a1b]: https://github.com/conectionist/online_shop_business_backend/commit/d639a1b
[B@dbe08b3]: https://github.com/conectionist/online_shop_business_backend/commit/dbe08b3
[B@dbfdff6]: https://github.com/conectionist/online_shop_business_backend/commit/dbfdff6
[B@de6e042]: https://github.com/conectionist/online_shop_business_backend/commit/de6e042
[B@dec6644]: https://github.com/conectionist/online_shop_business_backend/commit/dec6644
[B@e2c3f57]: https://github.com/conectionist/online_shop_business_backend/commit/e2c3f57
[B@eb702d4]: https://github.com/conectionist/online_shop_business_backend/commit/eb702d4
[B@ebc056d]: https://github.com/conectionist/online_shop_business_backend/commit/ebc056d
[B@eebb673]: https://github.com/conectionist/online_shop_business_backend/commit/eebb673
[B@f0bf035]: https://github.com/conectionist/online_shop_business_backend/commit/f0bf035
[B@fcb4fb3]: https://github.com/conectionist/online_shop_business_backend/commit/fcb4fb3
[F#1]: https://github.com/conectionist/online_shop_business_frontend/pull/1
[F#16]: https://github.com/conectionist/online_shop_business_frontend/pull/16
[F#24]: https://github.com/conectionist/online_shop_business_frontend/pull/24
[F#25]: https://github.com/conectionist/online_shop_business_frontend/pull/25
[F#26]: https://github.com/conectionist/online_shop_business_frontend/pull/26
[F#27]: https://github.com/conectionist/online_shop_business_frontend/pull/27
[F#34]: https://github.com/conectionist/online_shop_business_frontend/pull/34
[F#38]: https://github.com/conectionist/online_shop_business_frontend/pull/38
[F#39]: https://github.com/conectionist/online_shop_business_frontend/pull/39
[F#41]: https://github.com/conectionist/online_shop_business_frontend/pull/41
[F#42]: https://github.com/conectionist/online_shop_business_frontend/pull/42
[F#44]: https://github.com/conectionist/online_shop_business_frontend/pull/44
[F#45]: https://github.com/conectionist/online_shop_business_frontend/pull/45
[F#46]: https://github.com/conectionist/online_shop_business_frontend/pull/46
[F#47]: https://github.com/conectionist/online_shop_business_frontend/pull/47
[F#48]: https://github.com/conectionist/online_shop_business_frontend/pull/48
[F#49]: https://github.com/conectionist/online_shop_business_frontend/pull/49
[F#50]: https://github.com/conectionist/online_shop_business_frontend/pull/50
[F#51]: https://github.com/conectionist/online_shop_business_frontend/pull/51
[F#52]: https://github.com/conectionist/online_shop_business_frontend/pull/52
[F#53]: https://github.com/conectionist/online_shop_business_frontend/pull/53
[F#54]: https://github.com/conectionist/online_shop_business_frontend/pull/54
[F@02a35a8]: https://github.com/conectionist/online_shop_business_frontend/commit/02a35a8
[F@0601c02]: https://github.com/conectionist/online_shop_business_frontend/commit/0601c02
[F@12bad2b]: https://github.com/conectionist/online_shop_business_frontend/commit/12bad2b
[F@1e5a73e]: https://github.com/conectionist/online_shop_business_frontend/commit/1e5a73e
[F@1ef4846]: https://github.com/conectionist/online_shop_business_frontend/commit/1ef4846
[F@23799ed]: https://github.com/conectionist/online_shop_business_frontend/commit/23799ed
[F@2a0f4d7]: https://github.com/conectionist/online_shop_business_frontend/commit/2a0f4d7
[F@2f10a62]: https://github.com/conectionist/online_shop_business_frontend/commit/2f10a62
[F@339d855]: https://github.com/conectionist/online_shop_business_frontend/commit/339d855
[F@376fe50]: https://github.com/conectionist/online_shop_business_frontend/commit/376fe50
[F@388117a]: https://github.com/conectionist/online_shop_business_frontend/commit/388117a
[F@3abc059]: https://github.com/conectionist/online_shop_business_frontend/commit/3abc059
[F@4f05e7f]: https://github.com/conectionist/online_shop_business_frontend/commit/4f05e7f
[F@57cb129]: https://github.com/conectionist/online_shop_business_frontend/commit/57cb129
[F@5acd459]: https://github.com/conectionist/online_shop_business_frontend/commit/5acd459
[F@5f05a1a]: https://github.com/conectionist/online_shop_business_frontend/commit/5f05a1a
[F@60fb4aa]: https://github.com/conectionist/online_shop_business_frontend/commit/60fb4aa
[F@6ed4cf5]: https://github.com/conectionist/online_shop_business_frontend/commit/6ed4cf5
[F@756a76e]: https://github.com/conectionist/online_shop_business_frontend/commit/756a76e
[F@7bdb4df]: https://github.com/conectionist/online_shop_business_frontend/commit/7bdb4df
[F@7d78399]: https://github.com/conectionist/online_shop_business_frontend/commit/7d78399
[F@80a926c]: https://github.com/conectionist/online_shop_business_frontend/commit/80a926c
[F@8723c94]: https://github.com/conectionist/online_shop_business_frontend/commit/8723c94
[F@8d521a1]: https://github.com/conectionist/online_shop_business_frontend/commit/8d521a1
[F@8d58b3b]: https://github.com/conectionist/online_shop_business_frontend/commit/8d58b3b
[F@8f6c144]: https://github.com/conectionist/online_shop_business_frontend/commit/8f6c144
[F@924b95f]: https://github.com/conectionist/online_shop_business_frontend/commit/924b95f
[F@9887b0f]: https://github.com/conectionist/online_shop_business_frontend/commit/9887b0f
[F@9eb16b0]: https://github.com/conectionist/online_shop_business_frontend/commit/9eb16b0
[F@a23700a]: https://github.com/conectionist/online_shop_business_frontend/commit/a23700a
[F@a8b1d13]: https://github.com/conectionist/online_shop_business_frontend/commit/a8b1d13
[F@a8d31ba]: https://github.com/conectionist/online_shop_business_frontend/commit/a8d31ba
[F@afb5991]: https://github.com/conectionist/online_shop_business_frontend/commit/afb5991
[F@b244b4e]: https://github.com/conectionist/online_shop_business_frontend/commit/b244b4e
[F@b2cc11a]: https://github.com/conectionist/online_shop_business_frontend/commit/b2cc11a
[F@b3ecb24]: https://github.com/conectionist/online_shop_business_frontend/commit/b3ecb24
[F@bb7ef02]: https://github.com/conectionist/online_shop_business_frontend/commit/bb7ef02
[F@bc432ea]: https://github.com/conectionist/online_shop_business_frontend/commit/bc432ea
[F@bc731e1]: https://github.com/conectionist/online_shop_business_frontend/commit/bc731e1
[F@bf26099]: https://github.com/conectionist/online_shop_business_frontend/commit/bf26099
[F@c45af9c]: https://github.com/conectionist/online_shop_business_frontend/commit/c45af9c
[F@c774769]: https://github.com/conectionist/online_shop_business_frontend/commit/c774769
[F@c78e910]: https://github.com/conectionist/online_shop_business_frontend/commit/c78e910
[F@ccb62eb]: https://github.com/conectionist/online_shop_business_frontend/commit/ccb62eb
[F@d1f3739]: https://github.com/conectionist/online_shop_business_frontend/commit/d1f3739
[F@d63f46f]: https://github.com/conectionist/online_shop_business_frontend/commit/d63f46f
[F@db2b8bb]: https://github.com/conectionist/online_shop_business_frontend/commit/db2b8bb
[F@dd6cc35]: https://github.com/conectionist/online_shop_business_frontend/commit/dd6cc35
[F@e3c8562]: https://github.com/conectionist/online_shop_business_frontend/commit/e3c8562
[F@e59a702]: https://github.com/conectionist/online_shop_business_frontend/commit/e59a702
[F@f4e9ce4]: https://github.com/conectionist/online_shop_business_frontend/commit/f4e9ce4
[F@fc80c96]: https://github.com/conectionist/online_shop_business_frontend/commit/fc80c96
[M#1]: https://github.com/conectionist/online_shop_business_android_admin/pull/1
[M#2]: https://github.com/conectionist/online_shop_business_android_admin/pull/2
[M#3]: https://github.com/conectionist/online_shop_business_android_admin/pull/3
[M#4]: https://github.com/conectionist/online_shop_business_android_admin/pull/4
[M#5]: https://github.com/conectionist/online_shop_business_android_admin/pull/5
[M@00a1e2d]: https://github.com/conectionist/online_shop_business_android_admin/commit/00a1e2d
[M@14939b1]: https://github.com/conectionist/online_shop_business_android_admin/commit/14939b1
[M@2a66199]: https://github.com/conectionist/online_shop_business_android_admin/commit/2a66199
[M@3ca70a3]: https://github.com/conectionist/online_shop_business_android_admin/commit/3ca70a3
[M@538bddc]: https://github.com/conectionist/online_shop_business_android_admin/commit/538bddc
[M@7056f83]: https://github.com/conectionist/online_shop_business_android_admin/commit/7056f83
[M@b56da71]: https://github.com/conectionist/online_shop_business_android_admin/commit/b56da71
[M@be2240d]: https://github.com/conectionist/online_shop_business_android_admin/commit/be2240d
[M@d3033b2]: https://github.com/conectionist/online_shop_business_android_admin/commit/d3033b2
[M@d9d158d]: https://github.com/conectionist/online_shop_business_android_admin/commit/d9d158d
[M@e8790fc]: https://github.com/conectionist/online_shop_business_android_admin/commit/e8790fc
[M@edde2ce]: https://github.com/conectionist/online_shop_business_android_admin/commit/edde2ce
