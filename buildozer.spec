
[app]

title = LoanPayEst
package.name = loanpayest
package.domain = org.loanpayest

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0.0
requirements = python3,kivy
p4a.branch = develop

orientation = portrait
fullscreen = 0

android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1

android.api = 35
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.accept_sdk_license = True
