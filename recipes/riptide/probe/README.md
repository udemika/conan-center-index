# riptide (probe recipe)

Read-only diagnostics only. `conan create` runs this recipe's `build()` on the
self-hosted runners and prints host / network / environment details to the job
log. It builds no artifacts and never fails the build.
