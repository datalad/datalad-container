### 🐛 Bug Fixes

- Docker adapter: extract `docker save` tarballs with the `tar` extraction filter where Python supports it.  Python 3.12 and 3.13 (other than Debian's) warned that 3.14 changes the default, which DataLad's pytest plugin turns into an error, failing `containers-add` of docker images in tests.  (by [@yarikoptic](https://github.com/yarikoptic))
