[app]

title = Jojo Notes
package.name = jojonotes
package.domain = org.jojonotes

version = 0.0.1

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,md

requirements = python3,kivy,pyjnius,markdown-it-py

orientation = portrait

# Python for Android
p4a.branch = develop

# Android SDK
android.api = 36
android.minapi = 23
android.ndk = 29
android.archs = arm64-v8a

android.accept_sdk_license = True