
[app]

title = LoanPayEst
package.name = loanpayest
package.domain = org.loanpayest

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0.0
requirements = python3,kivy
p4a.branch = develop

android.api = 35
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = False

android.api = 35
android.minapi = 23
android.sdk_path = /usr/local/lib/android/sdk

orientation = portrait
fullscreen = 0

[buildozer]

log_level = 2
warn_on_root = 1
