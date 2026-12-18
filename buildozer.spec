[app]

# (str) Title of your application
title = Muhammed Ali AI

# (str) Package name
package.name = muhammedaliai

# (str) Package domain (needed for android/ios packaging)
package.domain = org.muhammedali

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,jpeg,kv,atlas,html,json,css,js,webp

# (list) List of inclusions using pattern matching
#source.include_patterns = assets/*,images/*.png

# (list) Source files to exclude (let empty to exclude nothing)
#source.exclude_exts = spec

# (list) List of directory to exclude (let empty to exclude nothing)
#source.exclude_dirs = tests, bin, venv

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,images/*/*.jpg

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy,flask,requests,werkzeug,urllib3,certifi,charset-normalizer,idna

# (str) Custom source folders for requirements
#requirements.source.kivy = ../../kivy

# (list) Garden requirements
#garden_requirements =

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (str) Supported orientations (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT_TO_PY2

#
# OSX Specific
#

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (string) Presplash background color (for android 21+)
# Supported formats are: #RRGGBB #AARRGGBB or one of the following names:
# red, blue, green, black, white, gray, cyan, magenta, yellow, lightgray,
# darkgray, grey, lightgrey, darkgrey, aqua, fuchsia, lime, maroon, navy,
# olive, purple, silver, teal.
android.presplash_color = #121212

# (string) Presplash animation effect on Android (see https://developer.android.com/training/animation/reveal-or-animate?hl=tr)
#android.presplash_lottie = "path/to/lottie/file.json"

# (str) Adaptive icon foreground filename (used for android 8+)
#android.adaptive_icon_foreground = %(source.dir)s/data/icon_fg.png

# (str) Adaptive icon background filename (used for android 8+)
#android.adaptive_icon_background = %(source.dir)s/data/icon_bg.png

# (list) Permissions
android.permissions = INTERNET,CAMERA,RECORD_AUDIO,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

# (int) Target Android API, should be as high as possible.
android.api = 34

# (int) Minimum API your APK / AAB will support.
android.minapi = 21

# (int) Android SDK version to use
#android.sdk = 20

# (str) Android NDK version to use
#android.ndk = 25b

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
#android.ndk_path =

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
#android.sdk_path =

# (str) ANT directory (if empty, it will be automatically downloaded.)
#android.ant_path =

# (bool) If True, then skip trying to update the Android SDK
# This can be useful to avoid excess Internet downloads or save time
# when an empty cache is disposed on a CI system
#android.skip_update = False

# (bool) If True, then automatically accept SDK license
# agreements. This is intended for automation only. If set to False,
# the default, you will be shown the license when first running
# buildozer.
android.accept_sdk_license = True

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Full name including package path of the Java class that implements Android Activity
# use that parameter together with android.entrypoint to set custom Java class instead of PythonActivity
#android.activity_class_name = org.kivy.android.PythonActivity

# (str) Extra xml to write directly inside the <manifest> element of AndroidManifest.xml
# use that parameter to provide a custom android manifest
#android.extra_manifest_xml = ./src/android/extra_manifest.xml

# (str) Extra xml to write directly inside the <application> element of AndroidManifest.xml
# use that parameter to provide a custom android manifest application
#android.extra_manifest_application_xml = ./src/android/extra_manifest_application_xml.xml

# (str) gradle dependencies to add (see https://developer.android.com/training/dependency-management/adding-dependencies#groovy)
#android.gradle_dependencies =

# (bool) Enable AndroidX support. Enable when 'android.gradle_dependencies'
# is used.
android.enable_androidx = True

# (list) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
# In default mood, arm64-v8a is enabled
android.archs = arm64-v8a, armeabi-v7a

# (bool) enables Android auto backup feature (Android API >=23)
android.allow_backup = True

# (str) XML file for custom backup rules (see android.allow_backup)
#android.backup_rules =

# (str) If you need to fair for larger APK, you can specify the option below
#android.extract_keystores =

# (list) Application meta-data to DJango/Kivy/etc.
#android.meta_data =

# (str) Python for android (p4a) branch to use, defaults to master
p4a.branch = develop

# (str) OUString for p4a git clone url (if empty, default will be used)
#p4a.url =

# (str) Git commit to use from p4a repo, if empty, latest will be used
#p4a.commit =

# (str) The directory in which python-for-android should look for your own build recipes (if any)
#p4a.local_recipes =

# (str) Filename to use for libpymodules.so
#p4a.索 =

# (str) Bootstrap to use for android builds
# p4a.bootstrap = sdl2

# (int) port number to specify an explicit port for python-for-android
#p4a.port =

# (bool) indicate if the application should be compiled with stirrup
#p4a.use_stirrup = False

# (bool) If True, then use virtualenv for python-for-android
#p4a.use_venv = True

# (str) Extra arguments to pass to p4a buildozer
#p4a.extra_args =

#
# Python for android (p4a) specific
#

# (str) python-for-android fork to use, if empty defaults to upstream
#p4a.fork = kivy

# (bool) Agrresive cleaning of buildozer cache
#p4a.clean_build = False

# (str) Build tools version to use
android.build_tools_version = 34.0.0

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 1

