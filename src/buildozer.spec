[app]

title = Jojo Notes
package.name = jojonotes
package.domain = org.jojonotes

version = 0.1.4

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,md,json

requirements = python3, kivy, pyjnius, markdown-it-py[linkify], mdit-py-plugins, pygments

orientation = portrait

p4a.branch = develop

android.api = 36
android.minapi = 24
android.ndk = 29
android.archs = arm64-v8a
android.permissions = MANAGE_EXTERNAL_STORAGE
android.accept_sdk_license = True