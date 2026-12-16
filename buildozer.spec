[app]

# (str) Title of your application
title = Muhammed Ali AI

# (str) Package name
package.name = muhammedaliai

# (str) Package domain (needed for android/ios packaging)
package.domain = org.muhammedaliai

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,html,css,js,json

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,flask,requests,urllib3,certifi,charset-normalizer,idna

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (list) Supported orientations
# (one of landscape, sensorLandscape, portrait or sensorPortrait)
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

# (string) Presplash background color (for android presplash)
# Supported formats are #RRGGBB #AARRGGBB or one of the following names:
# red, blue, green, black, white, gray, cyan, magenta, yellow, lightgray,
# darkgray, grey, lightgrey, darkgrey, aqua, fuchsia, lime, maroon, navy,
# olive, purple, silver, teal.
android.presplash_color = #000000

# (string) Presplash animation effect on show (see Android developers guide for valid effects)
#android.presplash_animation = fade

# (list) Permissions
android.permissions = INTERNET

# (str) OUString argument to pass to keytool
#android.oustring =

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (int) Android SDK version to use
#android.sdk = 20

# (str) Android NDK version to use
android.ndk = 25b

# (int) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
#android.ndk_path =

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
#android.sdk_path =

# (str) ANT directory (if empty, it will be automatically downloaded.)
#android.ant_path =

# (bool) If True, then skip trying to update the Android SDK
# This can be useful to avoid excess Internet downloads or if you are offline
#android.skip_update = False

# (bool) If True, then automatically accept SDK licenses
# This can be useful to avoid excess Internet downloads or if you are offline
android.accept_sdk_license = True

# (str) Android entry point, default is ok for kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Full name including package path of the Java class that implements Android Activity
# use that parameter together with android.entrypoint to set custom Python class instead of Android Activity
#android.activity_class_name = org.kivy.android.PythonActivity

# (str) Extra xml to write directly inside the <manifest> element of AndroidManifest.xml
# use that parameter to provide a valid xml quick fix, but use this only as last resort, it may break
# your app or cause strange issues.
#android.extra_manifest_xml = ./src/android/extra_manifest.xml

# (str) Extra xml to write directly inside the <manifest><application> tag of AndroidManifest.xml
# use that parameter to provide a valid xml quick fix, but use this only as last resort, it may break
# your app or cause strange issues.
#android.extra_manifest_application_xml = ./src/android/extra_manifest_application_xml.xml

# (str) Gradle dependencies to add (see https://developer.android.com/training/dependency-dependencies for more details)
#android.gradle_dependencies =

# (bool) Enable AndroidX supports. New for patch release 1.5.0.
#experimental.android_x = True

# (list) Java class to add as an Android Activity project
#android.add_java_class_dir =

# (list) Java jar files to add to the libs so that they can be included in the apk
#android.add_jars =

# (list) Put these files as assets in the apk
#android.add_assets =

# (list) Put these files as libs in the apk
#android.add_libs_armeabi = libs/armeabi/*.so
#android.add_libs_armeabi_v7a = libs/armeabi-v7a/*.so
#android.add_libs_arm64_v8a = libs/arm64-v8a/*.so
#android.add_libs_x86 = libs/x86/*.so
#android.add_libs_x86_64 = libs/x86_64/*.so

# (list) List of inclusions using pattern matching
#include_exts = py,png,jpg,kv,atlas

# (list) Source files to exclude (let empty to exclude nothing)
#source.exclude_exts = spec

# (list) List of directory to exclude (let empty to exclude nothing)
#source.exclude_dirs = tests, bin, venv

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,images/*/*.jpg

# (str) Android build tools version to use
android.build_tools = 33.0.2

# (str) Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a, armeabi-v7a

# (int) overrides automatic versionCode computation (used in peer groups)
#android.numeric_version = 1

# (bool) enables Android auto backup feature (Android API >=23)
android.allow_backup = True

# (str) XML file for custom backup rules (see official Android documentation)
#android.backup_rules =

# (str) If you need to insert variables into your AndroidManifest.xml
# see https://developer.android.com/training/basics/data-storage/shared-preferences.html
#for more details
#android.manifest_placeholders =

# (bool) skip byte compile for .py files
#android.no-byte-compile-python = False

# (str) The format used to package the app for release mode (aab or apk or aar).
android.release_artifact = aab

# (str) The format used to package the app for debug mode (aab or apk or aar).
android.debug_artifact = apk

#
# Python for android (p4a) specific
#

# (str) python-for-android branch to use, if none specified it will use the default (master)
#p4a.branch = master

# (str) python-for-android specific commit to use, instead of a branch
#p4a.commit = HEAD

# (str) python-for-android git clone directory (if empty, it will be automatically cloned from github)
#p4a.source_dir =

# (str) The directory in which python-for-android should look for your own build recipes (if empty)
#p4a.local_recipes =

# (str) Filename to the custom hook for p4a
#p4a.hook =

# (str) Bootstrap to use for android builds
# (list) available bootstraps: sdl2, webview, service_only
#p4a.bootstrap = sdl2

# (str) vm additional arguments
#p4a.port =

# (list) blacklist any python modules from courtesy of blacklist
#p4a.blacklist =

# (list) whitelist any python modules from courtesy of whitelist
#p4a.whitelist =

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = no, 1 = yes)
warn_on_root = 1

# (str) Path to build directory (eg. /path/to/build_dir)
#build_dir = ./.buildozer

# (str) Path to local output directory (eg. /path/to/out_dir)
#bin_dir = ./bin
