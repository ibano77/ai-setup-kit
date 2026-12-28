# For the person who helps · kit v3 (28 Dec 2026)
*[Italiano](for-your-helper.it.md)*

For the relative, colleague or IT person who helps someone set up Claude with this kit, or who runs the Mac. One page. "The user" is the person who will use Claude.

## Before you touch anything: three questions
1. **Who owns the computer?** An office computer (Mac or Windows, also for the website alone), or no administrator password: **ask the owner first** and wait for a yes. The owner is the person who decides: the head of the school or office, not only the technician. Don't borrow the password and don't look for a way round it.
2. **Will Claude see patients', clients', pupils' or other people's data?** Data about clients, patients, pupils, citizens or members, also when you are a volunteer: **keep it out**, first names too. Being the owner, or a professional yourself, is not enough to change that: first a written answer from a privacy adviser or a lawyer other than yourself, and in an office, school or club also a yes from whoever runs it. The client's yes alone is not enough. A friend's or relative's data: ask them. Every file Claude opens is processed on Anthropic's servers. Your yes, or a paid plan, does not settle this.
3. **Do several people use this Mac?** Each needs their own macOS account and their own Claude account. If they all share one macOS account, stop: the owner makes one for the user first (System Settings › Users & Groups › Add User). If Claude was already used in the shared one, sign out of it there.

**An office Windows PC?** Steps 1–4 only, on the website or in the app: they paste rules into the user's own Claude account, open no folder and run nothing in a terminal. Decide which account and e-mail the office allows. **A child?** Anthropic's terms ask for 18 years or more (read 24 Dec 2026).

## Who does what
| Step | Who | On which account |
|---|---|---|
| Buy a plan, accept the terms | The user | Their own Claude account |
| [Quick start](../QUICKSTART.md), steps 1–4 | The user; you can sit beside them | Their own macOS and Claude accounts |
| Quick start step 5, choosing the folder | **The user presses Allow for that folder, not you. Nobody presses Allow for deleting** | The same |
| An administrator's password, if the Mac asks ([runbook](../setup-kit/runbook/runbook.md) step 3) | The Mac's administrator types it, after reading what it is for | The user's macOS account. **Do not make it an administrator** |
| Uploading files, answering `/kit-setup` (steps 7 and 8) | The user, with you if they like | The user's |
| The line in Terminal (step 9, optional) | You, if you can read what it does. If not, skip it | The user's macOS account |

**Set it up inside the user's macOS account, not in yours.** Folder permissions given in another account don't help them, and some permissions, such as screen recording, count for the whole Mac.

## A second login on the Mac
For two or more people who share one login. **Who moves?** The person with less in the old login; the other stays. Before you start, write down the address of the Quick start page. An administrator does it; about ten minutes (a guess). From [Apple's help page](https://support.apple.com/guide/mac-help/add-a-user-or-group-mchl3e281fc9/27/mac/27), read 24 Dec 2026.
1. Open Apple menu › System Settings › Users & Groups and click **Add User**. The Mac may ask for a password.
2. Next to New User choose **Standard**. Write a name and a password for the new person, then click **Create User**.
3. Apple menu › **Log Out**, then sign in with the new name. The desktop is empty: nothing is lost. The old photos and documents stay in the old login. To go back: Log Out and choose the old name.
4. Was Claude already open in the old login? Sign out of Claude there. Then do the Quick start in the new one.

## Passwords
- **Never send a password or a code by message, e-mail or chat**, and never ask for one. The user types theirs; the administrator types theirs.
- Helping from a distance? Share the screen, and look away while they type.
- Don't sign in to your own Claude account on their Mac.

## If the answer is no
No to the Mac: the user can do steps 1–4 on a computer of their own. No to the data: the kit still works, with invented examples or files that hold no one's data.

## What to give back
Fill this in with the user and leave it with them. Write no passwords and no names.
```
Date: ____   Mac: ____   In the user's own macOS account: yes/no
Owner said yes: yes/no    Other people's data: kept out / written yes on ____
Training switch: on/off   Under the message box: Manual yes/no
Rules pasted, and where: ____   Three test questions passed: yes/no
Folder Claude can open: ____   Computer use: off/on
Administrator rights from an earlier kit: taken away/never given
Background check (watcher) installed: yes/no
Not done, or not sure: ____
```
**Before you leave, show them two things**: the Stop button, and [how to switch it all off](switch-off.md).
