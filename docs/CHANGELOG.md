# Changelog

## [2026-12-04] - Plugins made for AffinityPluginLoader run again

### Changed
- **Plugins you installed for AffinityPluginLoader keep working.** Replacing AffinityPluginLoader with the Affinity on Linux fixes now moves them to `aol/apl-plugins` instead of deleting them, with their settings in `aol/apl-config`, and the fixes run them from there through a compatibility layer. They show in Affinity's Preferences as before. Tried with LoginFix, Wine DPI, NativePortal, HighlightOutline and FontSync. WineFix is still removed: the fixes and the Affinity Wine builds replace it. From the Affinity on Linux fixes [1.1.0](https://github.com/jfacemyer/AffinityOnLinuxLoader/releases/tag/v1.1.0).
- **The document's name in the menu bar is a plugin of its own**, [Affinity Document Title](https://github.com/jfacemyer/AffinityDocumentTitle), installed with the fixes. Your setting for it carries over; it now appears in Affinity's Preferences under "Affinity Document Title".

---

## [2026-11-23] - The Affinity on Linux fixes

### Added
- **The status area says where the install stands, and Continue picks up from there.** Above the progress bar it says what the prefix has, for example "Wine and everything Affinity needs are ready. Affinity is not installed yet.", and the next step. **Continue** takes exactly that step: setting up Wine, the missing Windows components, Affinity, or the Affinity on Linux fixes. It reads the prefix itself, so it holds after a restart, a cancel or a question answered by mistake. The window's header says the same in short: "Ready" only when Affinity and its fixes are installed, otherwise what is missing.
- **Thumbnails of Affinity documents in your file manager.** Dolphin, Nautilus, Nemo, Caja and Thunar show the preview Affinity saves in every .af, .afdesign, .afphoto and .afpub file, instead of a generic icon. Every install sets this up, including one made through the manager, and so does making a prefix the Default. If you have ever changed Dolphin's preview settings, tick **Affinity File** under Configure Dolphin > Interface > Previews; the installer says so when that applies.
- **The menu bar shows the name of the document you are working on**, in the empty space between the menus and the window buttons. It follows the document you switch to, and the space still moves and maximizes the window. Turn it off in Affinity's Preferences under "Affinity on Linux fixes": "Menu bar: Show the document's name". From the Affinity on Linux fixes 1.0.2.
- **No second download of an installer you already have.** Downloading Affinity first checks whether Serif's current installer is one an earlier install kept, and uses that copy instead of fetching 973 MB again.

### Changed
- **AffinityPluginLoader and WineFix are replaced by the Affinity on Linux fixes**, our own continuation of Noah Curoe's work, from [AffinityOnLinuxLoader](https://github.com/jfacemyer/AffinityOnLinuxLoader) and pinned by SHA-256. Installing it keeps your WineFix settings and removes AffinityPluginLoader, AffinityHook.exe included. The fixes appear in Affinity's Preferences as "Affinity on Linux fixes".
- **`affinity-on-linux.exe` loads the fixes itself**, so there is one launcher instead of two. A document whose path has a space now opens directly on a cold start, without waiting for the window first.
- **Three WineFix fixes are gone**, because the Affinity Wine builds make them unnecessary: command-line file opening, synchronous font enumeration and the Canva sign-in helper. Each was checked on Wine 11.22 with Affinity 3.3.3.
- **Wine 11.22 installs [`11.22-r3`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.22-r3)**, which has the first two fixes below.

### Fixed
- **A keystroke can no longer answer a question you did not see.** For a second and a half after a dialog appears, the installer and the manager ignore the keyboard in it, so typing in another window when "Install Affinity now?" pops up no longer answers it. Clicks work at once. Turning that offer down is now written in the log, with how to install Affinity later.
- **Signing in to Canva completes.** When the browser handed the sign-in back to Affinity, the launcher took the `affinity://` link for a file, found no such file and dropped it, so Affinity kept waiting. It now passes the link to the running Affinity, as Windows does, and keeps the sign-in code out of its log.
- **Installing no longer leaves Wine's own menu entries behind.** Creating the prefix, installing .NET and WebView2, and Affinity's own installer each let Wine add launchers and file types of its own, among them a second `affinity://` handler and a second handler for .af files that ran the system's Wine. Wine's menu builder is now off for the whole install, in the prefix's own settings as well, since the .NET installers ignored the first way of turning it off.
- **A prefix no longer keeps its own copy of the Affinity installer.** Each new prefix held a gigabyte copy of the installer after installing, beside the one copy kept for every prefix; it is now removed once that shared copy is there.
- **The task bar names the manager.** It could show the manager as another program, such as Vorta, with that program's icon: both run on Python, and the manager did not say which program it was.
- **Recent documents on the Welcome screen show thumbnails.** Images and other files that are not Affinity documents showed as black squares; PNG and JPEG files now show their picture, and other files their icon.
- **The install clock says what it means.** It showed a minute and 55 seconds as "1:55", which reads as an hour and 55 minutes; it now says "1m 55s". It also stopped at the end of Wine's setup and started again from zero for Affinity, when the two are one install; it now runs through both.
- **Show in Explorer opens your file manager.** The Resource Manager's Show in Explorer opened Wine's own explorer window; it now opens the folder in your desktop's file manager with the file selected.
- **The installer's Launch button loads the fixes.** It started Affinity.exe directly, so the plugin loader never loaded from it.
- **Opening an image or PDF in a running Affinity no longer reports a failure.** The file opened at once, but the launcher waited for a lock file that Affinity writes only for its own documents, then asked Affinity to open it again and said "Affinity did not open" it.
- **The color picker's Exact sampling mode takes effect.** Its setting was saved but never read.
- **Tab and Shift-Tab into a number field select its value**, as a click does, in the Transform panel and everywhere else Affinity has number fields with units. Before, the field got a focus ring but its value stayed unselected.
- **Open Folder in Explorer** in the File menu also opens your file manager.

---

## [2026-11-19] - Wine 11.22, printing everywhere

### Changed
- **Wine 11.22 is the recommended version**, installed from [`11.22-r1`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.22-r1) and pinned by SHA-256. It carries the whole Affinity patch set, rebased onto Wine 11.22. Wine 11.21 ([`11.21-r6`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.21-r6)) is the fallback; 11.20 stays installable but is no longer offered.

### Fixed
- **Printers show up in a Wine prefix made by another user**, such as the one an AppImage ships. Wine kept the builder's temporary folder, which does not exist on anyone else's machine, and without one it adds no printers: Affinity said "No printers installed". Wine now repairs a temporary folder that points nowhere and stores new ones per user.
- **A crash when a window is closed while it is being drawn** with the OpenGL renderer.
- **A rare crash in font enumeration** when several threads list the system fonts at once.
- **The installer downloads Tahoma again.** SourceForge, which hosts it, now refuses the browser identity the installer sends with "403 Forbidden", so the installer fell back to winetricks for it. It now retries a refused download under its own name.

---

## [2026-11-06] - Startup crash fix

### Changed
- **Wine 11.21 installs [`11.21-r6`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.21-r6) and Wine 11.20 [`11.20-r8`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.20-r8)**, which have the fix below.

### Fixed
- **Affinity no longer crashes at startup on some launches.** Affinity looks up fonts on several threads as it starts, and Wine could free a shared font object on one thread while another was still using it. On some machines this crashed every second or third launch.

---

## [2026-11-03] - Faster node editing

### Changed
- **Wine 11.21 installs [`11.21-r5`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.21-r5) and Wine 11.20 [`11.20-r7`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.20-r7)**, which have the fix below.

### Fixed
- **Editing the nodes of a dense path is much faster.** Affinity draws a small marker on every node of the path being edited, tens of thousands per frame on a detailed engraving, and Wine drew each one separately. It now draws runs of identical markers together, and the square roots Affinity's geometry code uses constantly run on the CPU's own instruction. While dragging a node, drawing the markers went from more than half of Affinity's time to a tenth.
- **The installer no longer starts Affinity in the background** after installing AffinityPluginLoader, only to stop it 15 seconds later. The plugin loader writes its settings at your first launch anyway. The installer now ends the Wine processes the install leaves running (Wine's services, the .NET compile service, WebView2's updater) when it finishes, instead of leaving them for the manager to report.
- **"This step" no longer sits at 100%** after a part of a step finishes; it shows the rest of the step's progress.
- **One-Click Setup starts right away** instead of sitting for half a minute. At every start the installer cloned ReturnColors (a 30 MB repository, then downloaded it again as a ZIP), and the setup waited for it. ReturnColors is now fetched only when you use it, as a 12 MB ZIP.
- **The installer says when it is waiting for you in Affinity's setup window**, and brings that window to the front. It could open behind the installer or low in a corner, and the install looked stalled while it waited for a click on Install.

---

## [2026-11-03] - Hang fix

### Changed
- **Wine 11.21 installs [`11.21-r4`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.21-r4) and Wine 11.20 [`11.20-r6`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.20-r6)**, which have the fixes below.

### Fixed
- **Opening a large file no longer hangs, and fills draw again.** WineFix's "bezier split guard" finds the code it patches by a byte pattern, and in these Wine builds the pattern matches the fill triangulation instead, which then gave up at once. Shapes drew without fills, and a fault inside Wine's drawing code could leave a lock held, freezing Affinity on a heavy vector file. The installer now turns that WineFix option off (these builds limit bezier splitting themselves), and Wine no longer faults or holds the lock when a fill cannot be computed.
- **Wine's "configuration is being updated" window no longer pops up over the installer**, which shows its own progress.
- **Horizontal scrolling** keeps the pointer position and no longer stutters, and the window holding the mouse no longer gets a stray "mouse left" message.
- **Pointed stroke corners** stop at the miter limit, as on Windows, instead of a fixed length.
- **Text:** cached glyphs follow the rendering mode, a missing font falls back to the system fonts, and unsupported font files no longer break a font collection.
- **Pen tablets:** a full packet queue drops its oldest packet, not the newest.

---

## [2026-11-02] - Wine 11.21, heavy vector art

### Changed
- **Wine 11.21 is the recommended version**, installed from [`11.21-r3`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.21-r3) and pinned by SHA-256. It carries the whole Affinity patch set, less two fixes Wine 11.21 now makes itself. The choices are now Wine 11.21 (recommended) and Wine 11.20 (fallback); 11.19 is no longer offered.
- **The 11.20 choice installs [`11.20-r4`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.20-r4)**, which has the fixes below.

### Fixed
- **Heavy vector art no longer stalls.** Selecting a dense engraving (138,000 curves) took two to three minutes, because Wine re-processed its outline each time; it now takes about 2 seconds, and nudging it 2 to 3 seconds.
- **Programs no longer crash as they exit.** Affinity's setup window, and any program that had drawn with Vulkan, crashed while closing (a core dump instead of a clean exit).
- **Selecting and nudging very large vector art is about three times faster.** On a 138,000-curve engraving, each select or nudge spent most of its time in Wine preparing a fill Affinity never uses and redrawing the same selection outline from scratch; a nudge now takes about 1 second instead of 2.5.
- **Two progress bars, each labeled with what it measures:** "Overall: 42% of One-Click Full Setup", which never moves back, and "This step", which starts again at each step and says whether its figure is downloaded bytes, parts done, or an estimate from the time the step usually takes.
- **The progress bar no longer races ahead at the start.** The first files the setup downloads each filled the whole bar, so it read 75% a minute in and then fell back to 1%; helper downloads during the Affinity install did the same for a moment. They now stay within their own small share.
- **Very large fills and strokes draw correctly.** Shapes with more than 65,535 points of geometry drew the wrong triangles, leaving holes or stray slivers.

---

## [2026-10-20] - Wine 11.20

### Changed
- **Wine 11.20 is the recommended version**, installed from [`11.20-r1`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.20-r1) and pinned by SHA-256. It carries the whole Affinity patch set from 11.19-r10. The choices are now Wine 11.20 (recommended) and Wine 11.19 (fallback); 11.18 is no longer offered. From Wine 11.20 itself: a fresh prefix no longer stalls on a large `/etc/hosts`, and pen tablets get a larger event queue.

### Fixed
- **Affinity's setup window no longer stays white** until you move the mouse over it. Its first frame was drawn from another thread after the window had gone idle, and Wine never put it on screen. The fix is in 11.20-r1; the 11.19 patch set has it too, but no 11.19 release does yet.

---

## [2026-10-16] - Wine 11.19-r10, no architecture warning

### Changed
- **The 11.19 choice installs [`11.19-r10`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.19-r10)**, pinned by SHA-256 like r9. Affinity's own installer no longer warns that installing is "not recommended" for this processor: it asks Windows' management service (WMI) for the processor type from its window, Wine gave it no answer, and it took that for an ARM machine. Four Wine fixes make that query answer; they also help other .NET programs that query WMI or use COM objects from their window.

---

## [2026-10-16] - Wine 11.19-r9, OpenGL

### Changed
- **The 11.19 choice installs [`11.19-r9`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.19-r9)**, pinned by SHA-256 like r8. It fixes Affinity on Wine's OpenGL renderer (the "OpenGL" renderer choice, or a prefix without a renderer setting):
  - **Tool flyouts and tooltips** were black boxes.
  - **The floating Help panel** came back from a studio switch with an empty white frame.

  Nothing changes on the Vulkan renderer.

### Fixed
- **A second click no longer starts a second setup.** While an action runs, the other action buttons say so instead of starting another one beside it. Two One-Click Full Setups at once unpacked Wine over each other, one deleted the other's download, and the setup stopped with "Wine setup failed".
- **Wine components after the fonts were missing their registry settings.** The direct font install created a second `C:\windows\Temp` folder (`Temp` beside Wine's `temp`), and winetricks' registry files were then not found: vcrun2022's and msxml's DLL overrides and the Vulkan renderer were never set. Affinity ran on Wine's own C++ runtime and crashed, and its setup could report .NET 3.5 missing. Fonts now use Wine's `temp`, and a stray `Temp` is folded back into it before the components are installed.
- **A prefix that lost its renderer setting gets Vulkan back.** The installer checks for the setting after the Wine components and sets it again if it is missing, and the manager does the same for each of its prefixes while nothing runs in it (noted in the prefix's log). A renderer that was chosen, such as OpenGL, is kept.

---

## [2026-10-16] - Faster setup, WineFix wine-fixes-4

### Changed
- **The plugin loader and WineFix come from [`wine-fixes-4`](https://github.com/jfacemyer/AffinityPluginLoader/releases/tag/wine-fixes-4)**, pinned by SHA-256 like wine-fixes-3. New in it: the sub-tool panel (the shape tools, for example) keeps two columns after a studio switch, instead of coming back as one column running the height of the window.
- **Faster setup:** the core fonts and Tahoma are copied and registered directly (about 6 s each, from 94 s and 16 s), and stopping Wine between steps no longer waits 20 s for a process that never leaves by itself.
- **The WebView2 step no longer stalls:** its setup leaves Edge Update running, which held the step for up to an hour. Edge Update is stopped once the runtime is in place.
- The progress line shows when the current operation started and how long it has taken, and the log records the total.
- The installer's dialogs stay above its window.

### Fixed
- A fresh install could come up on Wine's OpenGL renderer instead of Vulkan: stopping Wine right after a setting was written could cut off Wine's registry save. Wine's server now always gets time to finish saving.

---
## [2026-10-15] - Wine 11.19-r8, Help works

### Changed
- **The 11.19 choice installs [`11.19-r8`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.19-r8)**, pinned by SHA-256 like r7. It fixes:
  - **Help:** the Help panel shows its pages on every opening, floating or docked, and they stay while you work in Affinity. Before, it was blank from the second opening, went blank whenever Affinity redrew its panels, and showed black boxes when the pointer moved over a page.
  - **Updating Wine in an existing install** no longer shows "This application could not be started" two to four times.
  - **Faster drawing of selections and node edits** (about 7% and 15% more frames), and less waiting in Affinity's thread pool.
  - **Ctrl and Shift drops** from the file manager reach Affinity as such.
- **Installing Affinity v3 also installs the WebView2 runtime**, so Help works without the separate button. If that install fails, the installer says so and points to the button.
- .NET native images are compiled after the settings patch, not before: a fresh install could otherwise crash at the first start.
- The OpenCL prompt describes the current state, and the checksum check in the log names the Wine release it verified.

---

## [2026-10-13] - Wine 11.19-r7

### Changed
- **The 11.19 choice installs [`11.19-r7`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.19-r7)**, pinned by SHA-256 like r6. It fixes:
  - **Dragging files from Wayland applications onto the canvas:** drops from Dolphin on Plasma were refused or canceled, and could crash Affinity with "Unrecoverable system error".
  - **Copy and paste between documents:** the paste sometimes did nothing until a second copy. The clipboard briefly had no owner during a copy, and Klipper restored its previous entry.
  - **Dropping a file on the toolbar:** after the drag had passed over the canvas, the file opened only once focus moved to another window.
  - The OpenCL bridge work and wined3d fixes from the 11.18 set, sign-in metadata, and much faster reads in Affinity's PDF importer.

---

## [2026-10-13] - Pinned Wine builds, merged upstream

### Changed
- **The 11.19 and 11.18 choices install pinned builds**: 11.19 is [`11.19-r6`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.19-r6) (adds pen pressure through WinTab and correct window coordinates across DPI awareness) and 11.18 is [`11.18-r1`](https://github.com/jfacemyer/Affinity-Wine-Builder/releases/tag/11.18-r1). Each download is checked against a SHA-256 in `AffinityLinuxInstaller.py` and refused if it differs.
- Merged the upstream changes of 2026-10-10: the two-version picker, the WebView2 runtime installed as Windows 11, and the updated documentation. `msedgewebview2.exe` itself stays set to Windows 7: on Wine 11.19 with runtime 142 its processes all stay up as Windows 7, while as Windows 11 its GPU processes die and the Help window stays empty.
- WinMetadata is still set up by asking the Wine build whether it implements `RoResolveNamespace`, not by version number.

---

## [2026-10-10] - Wine 11.18/11.19 and WebView2 Install Fix

### Changed

#### Wine versions replaced with 11.18 and 11.19
- **Installer now offers only Wine 11.19 (Recommended) and Wine 11.18 (fallback)**
  - Removed 9.14, 10.10, 11.12, and 11.12-v4 options from all version pickers in `AffinityLinuxInstaller.py`
  - Both builds come from [Affinity-Wine-Builder](https://github.com/ryzendew/Affinity-Wine-Builder/releases/tag/11.18)
  - 11.19: full Affinity patch set through 0085 (Direct2D throughput/brush-latency, wined3d Vulkan presentation, OpenCL dispatcher, color/printing/login fixes)
  - 11.18: login fix + performance patches (D2D geometry cache, OpenCL cache, SDR white-level, printer mapping)
- **Updated documentation** (`README.md`, `docs/WINE-VERSIONS.md`, `docs/INSTALLATION.md`, `docs/Known-issues.md`, `Guide/GUI-Installer-Guide.md`) to reference only 11.18/11.19

### Fixed

#### WebView2 Runtime stays on Windows 11 (Win7 breaks it)
- **WebView2 requires Windows 10 or higher — no Win7 anywhere in its path**
  - Pinning `msedgewebview2.exe` to Windows 7 makes it abort with "Microsoft Edge requires Windows 10 or higher"
  - The installer installs the runtime under Win11 and pins `msedgewebview2.exe` to Win11 explicitly
  - Removed the now-resolved "Microsoft Edge WebView2: Help Window Is Empty" entry from Known Issues
- **Removed the obsolete "Wine 11.12 skips the Canva sign-in fix" note** — both 11.18 and 11.19 carry the login metadata, so the fix applies on either

---

## [2025-12-04] - Documentation Restructure and Updates

### Added

#### Merged Pull Requests
- **[#91](https://github.com/ryzendew/AffinityOnLinux/pull/91)** - Implement GPU detection and selection in installer for multi-GPU users
  - Added GPU detection functionality to help users with multiple GPUs select the correct one
  - Enhanced `AffinityLinuxInstaller.sh` with 212+ lines of GPU selection logic
  - Improves compatibility for laptops and systems with integrated + dedicated GPUs

#### New Documentation Structure
- **Created comprehensive documentation files** in new `docs/` folder
  - `INSTALLATION.md` - Complete installation guide for all methods
  - `SYSTEM-REQUIREMENTS.md` - Supported distributions and dependencies
  - `WINE-VERSIONS.md` - Wine version information and recommendations
  - `HARDWARE-ACCELERATION.md` - GPU acceleration options guide
  - `LEGACY-SCRIPTS.md` - Command-line installation scripts documentation
  - `CONTRIBUTING.md` - Contributing guidelines for the project

#### Enhanced Documentation
- **OpenCL Guide improvements**
  - Added Fedora/Nobara installation instructions for AMD GPUs
  - Added Arch Linux installation instructions for AMD GPUs
  - Complete rewrite with professional structure, verification steps, and troubleshooting
- **Python GUI Dependencies section** in README
  - Added collapsible details section with installation commands for all supported distributions

### Changed

#### Documentation Organization
- **Major README restructure**
  - Separated detailed content into dedicated documentation files
  - Cleaner, more navigable structure with organized documentation links
  - Maintained quick start guide in README for easy access
- **Wine version updates**
  - Updated supported Wine versions to 9.14 and 10.10 only
  - Removed references to 10.4, 10.4 v2, and 10.11
  - Updated all documentation to reflect current Wine version support
- **Hardware Acceleration guide rewrite**
  - More natural, professional tone
  - Better organization and flow
  - Clearer explanations of vkd3d-proton, DXVK, and OpenCL options
- **Known Issues comprehensive update**
  - Added all current GitHub issues (#89, #68, #53, #10, #41)
  - Organized by category (Application Crashes, Installation Issues, Distribution-Specific, etc.)
  - Added workarounds and links to GitHub issues
  - Better structure with clear sections

### Removed

#### Deprecated Documentation
- **Removed WARP.md** - Developer documentation file no longer needed
- **Removed OtherSoftware-on-Linux.md** - Content no longer relevant
- Removed references to deprecated files from README

### Fixed

#### PyQt6 Import Issues on Fedora
- **Fixed QSvgWidget import failure** on Fedora and other distributions where SVG support is in a separate package
  - Added graceful fallback when `PyQt6.QtSvgWidgets.QSvgWidget` is not available
  - Installer now continues to work even when SVG widget is missing (with warning)
  - Some icons may not display correctly when SVG widget is unavailable
- **Updated Fedora installation instructions** to include `python3-pyqt6-svg` package
  - Added to both README and installation documentation

#### Merged Pull Requests
- **[#90](https://github.com/ryzendew/AffinityOnLinux/pull/90)** - Fixed missing `fi` statement in shell script
  - Corrected syntax error in `AffinityLinuxInstaller.sh` that could cause script failures
  - Ensures proper script execution flow

#### Documentation Accuracy
- **Updated all cross-references** after file reorganization
- Fixed relative paths in documentation files after moving to `docs/` folder
- Updated Wine version references throughout all documentation files
- **Added window management crash issue** to known issues
  - Documented UI element moving causing crashes ([#108](https://github.com/ryzendew/Linux-Affinity-Installer/issues/108))
  - Clarified this is a Wine limitation that cannot be fixed
- **Added AppImage memory issue** to known issues
  - Documented excessive RAM usage and random crashes ([#106](https://github.com/ryzendew/Linux-Affinity-Installer/issues/106))
  - Noted this appears to be a random bug affecting the AppImage build
- **Added login/authentication issue** to known issues
  - Documented that logging into Affinity applications does not work due to Wine limitations
  - Clarified that applications work fully offline without authentication

### Technical Details

#### Files Modified
- `README.md` - Complete restructure with organized documentation links
- `docs/INSTALLATION.md` - New comprehensive installation guide
- `docs/SYSTEM-REQUIREMENTS.md` - New system requirements documentation
- `docs/WINE-VERSIONS.md` - Updated Wine version information
- `docs/HARDWARE-ACCELERATION.md` - Complete rewrite for better clarity
- `docs/OpenCL-Guide.md` - Professional rewrite with new installation instructions
- `docs/Known-issues.md` - Comprehensive update with current GitHub issues
- `docs/LEGACY-SCRIPTS.md` - New documentation file
- `docs/CONTRIBUTING.md` - New contributing guidelines

#### Files Removed
- `docs/WARP.md` - Deprecated developer documentation
- `docs/OtherSoftware-on-Linux.md` - No longer relevant

#### Statistics
- **New documentation files**: 6
- **Files removed**: 2
- **Files restructured**: 8
- **Documentation lines added**: ~500+
- **Documentation lines rewritten**: ~300+

---

### Summary

This update focused on improving documentation organization and accuracy:

1. **Better structure** - Separated long README into focused documentation files
2. **Cleaner organization** - All documentation now in dedicated `docs/` folder
3. **Updated information** - Wine versions, known issues, and installation instructions all current
4. **Professional presentation** - Rewritten guides with better clarity and natural tone
5. **Easier navigation** - Clear documentation links and organized sections

All documentation now reflects current project state and provides better user guidance.

---

## [2025-11-06] - Development Session

### Added

#### Enhanced Logging System
- **Comprehensive logging implementation** in `AffinityLinuxInstaller.py`
  - Added extensive logging throughout the installer script
  - Improved error tracking and debugging capabilities
  - Enhanced user feedback during installation processes
  - 290+ lines of logging code added

#### AMD GPU Support Enhancement
- **New launch option for Affinity v3 without OpenCL**
  - Added dedicated button/option for AMD users experiencing OpenCL compatibility issues
  - Created `AffinityWine10.17.sh` script (1,631 lines)
  - Provides alternative launch method for better AMD GPU compatibility

#### Funding and Sponsorship
- **Added funding support options**
  - Implemented Ko-fi integration
  - Added custom sponsorship link support
  - Created `.github/FUNDING.yml` configuration file

### Fixed

#### Font Rendering Issues
- **Resolved font display problems** across all Affinity application launchers
  - Fixed font issues in `AffinityDesigner.sh`
  - Fixed font issues in `AffinityPhoto.sh`
  - Fixed font issues in `AffinityPublisher.sh`
  - Fixed font issues in `Affinityv3.sh`
  - Fixed font issues in `AffinityLinuxInstaller.py`
  - Fixed font issues in `AffinityLinuxInstaller.sh`
  - Improved font handling and rendering consistency

### Changed

#### Documentation Updates
- **README.md improvements**
  - Updated project image/reference
  - Enhanced documentation content and clarity
  - Multiple iterative improvements to documentation structure
  - 122+ lines of documentation updates

#### Installer Enhancements
- **Major installer script improvements**
  - Significant code refactoring and feature additions
  - Enhanced user experience and error handling
  - Improved installation workflow
  - 626+ lines of code changes in `AffinityLinuxInstaller.py`

### Technical Details

#### Files Modified
- `AffinityScripts/AffinityLinuxInstaller.py` - Major updates with logging and features
- `AffinityScripts/AffinityWine10.17.sh` - New file for AMD OpenCL workaround
- `AffinityScripts/AffinityDesigner.sh` - Font fixes
- `AffinityScripts/AffinityPhoto.sh` - Font fixes
- `AffinityScripts/AffinityPublisher.sh` - Font fixes
- `AffinityScripts/Affinityv3.sh` - Font fixes
- `AffinityScripts/AffinityLinuxInstaller.sh` - Font fixes
- `README.md` - Documentation updates
- `.github/FUNDING.yml` - New funding configuration

#### Statistics
- **Total commits**: 11
- **Lines added**: ~2,000+
- **Lines modified**: ~100+
- **New files**: 2
- **Files modified**: 7

---

### Summary

This development session focused on improving the overall user experience and stability of the Affinity on Linux project. Key achievements include:

1. **Enhanced debugging capabilities** through comprehensive logging
2. **Better AMD GPU support** with dedicated OpenCL workaround
3. **Improved font rendering** across all application launchers
4. **Expanded funding options** for project sustainability
5. **Documentation improvements** for better user guidance

All changes maintain backward compatibility while adding new features and fixing critical issues.


