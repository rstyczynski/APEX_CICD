# E.29 manual verification after sprint closure

Verified 2026-12-08. The published manual uses source revision `6b3af99d7981816134e0b8c64fa2ff30fd3ad1ae`. Pages deployed revision `83877a70a1e24515970e27506c6bb3ab1e724d84`. Both public mode URLs returned the same HTML as the deployment checkout. [CLI manual](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e29/?mode=cli) · [VS Code manual](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e29/?mode=vscode) · [Successful deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/48025490383)

## CLI replay

Started in an empty exercise directory. Ran the displayed progress clone, sparse checkout and receiving clone. Added the GitHub partner remote and fetched its history inside the receiver. Branched from `263e004` and cherry-picked `87fca0f` with source attribution. The local exercise commit was `aba4dfce9b6b1d9233ec1acd974d1c8ce8199462`. The displayed PR inspection retrieved the accepted receiving check. The separate partner clone first appeared at the baseline release step. [Receiving PR and native check](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1)

## VS Code replay

Used an isolated desktop training window to exercise Git Clone, Add Remote, Fetch From All Remotes, and the Source Control Graph. Created a branch from the historical commit’s context menu, picked the partner commit and amended the source trailer. The local exercise commit was `818647ce65e6a9bea23d09edeeafdf941231b88e`. Inspected the receiver tag and project metadata, cloned the partner for its release, then selected the remaining component tags and inspected their sources. The operation images are embedded beside the instructions. [Step images](../screenshots/steps)

After publication a second empty directory received a fresh progress checkout. The installed VS Code extension test host used its built-in Git extension for cloning, remote setup, fetch, branch creation, Graph cherry-pick, amend and all five tag checkouts. It confirmed the partner directory was absent at the end of the transfer. The local exercise commit was `d0b83edee710bd1da5fc72b2ae4a018c1eca1067`.

All three local picks had parent `263e00439a251d8d18b0a191ba3120b57440d634`, identified source `87fca0fc9af49cdb1b736f529183117b80a00724` in the commit trailer and matched the accepted `268088c` source tree.

## Native release packages

Ran the shared download and verification commands against both fresh application checkout pairs. All five ZIP checksums, source commit IDs, file inventories and uncompressed bytes matched.

| Archive | Tag | Source commit | Native files | ZIP SHA-256 |
| --- | --- | --- | ---: | --- |
| e29-1.1.3.zip | v1.1.3 | 62fa8ff57cb4 | 47 | `3382c2b766643dbce19784afc54bf09b084c4e25579c1727c321add5732f40bd` |
| e29-1.2.0.zip | v1.2.0 | d3fd318357f2 | 44 | `6658816c4351717e6b2a937aca34d5ae57dbda57b7ff6f9cb03062e20768f4fe` |
| e29-foundation-2.0.1.zip | v2.0.1 | 89f8fe6ef999 | 55 | `15eb8d5654387b091f6f54db98f4d5548e061cceffe682681c501374782ed1f5` |
| e29-hello-2.0.0.zip | v2.0.0 | af1b0dbbdf48 | 49 | `cf5427f6eead243f6e8c8cae477bd5ccac1f032ab367f6961a6b74e6b2545e9b` |
| e29-world-2.0.0.zip | v2.0.0 | f9692bf561ee | 48 | `0082477e8369cda7c3ff779d2c6e3c7f5aeb0fc8b562c1cf8edee989fc166a9d` |

## Screenshots and commands

Checked all 33 Bash blocks for syntax and compared their text in the local and published editions. All 70 inline image references decoded and matched their source images, including 50 distinct VS Code step images. In the live browser, VS Code mode showed 68 figures and CLI mode showed 10. Every visible image loaded. Both modes exposed the native deployment commands. Both corrected gallery links resolved to the R29-2 heading on GitHub.

| Public content | SHA-256 |
| --- | --- |
| Manual, both mode URLs | `3d3204532faf6f2a5946d1d45acb05ac2f17a6fa2dca00fce617639719a2fcb9` |
| Screenshot gallery | `5f213c64343d93231cd297bc052e6d75dbd734cf78cb515b2dc995b55e60dae2` |

## Oracle checks and migration failure handling

On the separate fresh chapter 9 checkout, SQLcl 25.4.1.0 build 25.4.1.022.0618 executed both read-only assertions. App 829004 preserved greeting 1, `Hello World`, and exactly one submitted greeting, row 21, `Hello E29 World review`. Both saved configurations matched. App 829003 reported Foundation, Hello and World at 2.0.0, both maintenance flags at zero and the expected configurations.

The migration guard refused the installed app with ORA-20411. The fresh visual replay’s initial observation refused its already updated counterpart with ORA-20381. For Hello and World, executed the published Bash interruption blocks with a native-call test double for six scenarios each. All twelve returned the expected exit status and invoked deployment only after the required interruption marker, traffic and recovery checks passed.

This verification used the retained Oracle installations for read-only assertions and guard checks. The write-bearing installation, migration windows and browser submission on newly provisioned targets retain their original sprint evidence. [Original migration results](qualified-results.json) · [Original browser acceptance](browser-acceptance.md)
