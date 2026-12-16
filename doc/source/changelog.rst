.. _ref_release_notes:

Release notes
#############

This document contains the release notes for PyWorkbench.

.. vale off

.. towncrier release notes start

`0.15.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.15.0>`_ - December 16, 2026
=========================================================================================

.. tab-set::


  .. tab-item:: Added

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Fix: Prevent path traversal in download_file()
          - `#450 <https://github.com/ansys/pyworkbench/pull/450>`_

        * - Chore: update dependabot grouping and auto approve
          - `#466 <https://github.com/ansys/pyworkbench/pull/466>`_

        * - Fix: harden Workbench launcher against unquoted path and command injection.
          - `#471 <https://github.com/ansys/pyworkbench/pull/471>`_

        * - Support aedt integration
          - `#492 <https://github.com/ansys/pyworkbench/pull/492>`_


  .. tab-item:: Fixed

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Fix: update dependabot patterns
          - `#460 <https://github.com/ansys/pyworkbench/pull/460>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: update CHANGELOG for v0.14.0
          - `#335 <https://github.com/ansys/pyworkbench/pull/335>`_

        * - Replace ExampleData with ansys-tools-common utility
          - `#346 <https://github.com/ansys/pyworkbench/pull/346>`_

        * - Chore: bump black from 23.7.0 to 26.10.0 in the pre-commit-hooks group
          - `#469 <https://github.com/ansys/pyworkbench/pull/469>`_

        * - Chore: bump the docs-deps group with 3 updates
          - `#494 <https://github.com/ansys/pyworkbench/pull/494>`_


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Bump version t0 0.15
          - `#337 <https://github.com/ansys/pyworkbench/pull/337>`_

        * - Chore: bump ansys/actions from 10.2.12 to 10.3.0
          - `#338 <https://github.com/ansys/pyworkbench/pull/338>`_

        * - Chore: bump ansys-sphinx-theme from 1.7.2 to 1.8.0
          - `#343 <https://github.com/ansys/pyworkbench/pull/343>`_

        * - Chore: bump ansys-sphinx-theme from 1.8.0 to 1.8.1
          - `#344 <https://github.com/ansys/pyworkbench/pull/344>`_

        * - Chore: bump ansys-sphinx-theme from 1.8.1 to 1.8.2
          - `#347 <https://github.com/ansys/pyworkbench/pull/347>`_

        * - Chore: bump safety from 3.7.0 to 3.8.0
          - `#348 <https://github.com/ansys/pyworkbench/pull/348>`_

        * - Chore: bump safety from 3.8.0 to 3.8.1
          - `#349 <https://github.com/ansys/pyworkbench/pull/349>`_

        * - Chore: bump pytest from 9.0.3 to 9.1.0
          - `#352 <https://github.com/ansys/pyworkbench/pull/352>`_

        * - Chore: bump ansys-sphinx-theme from 1.8.2 to 1.9.0
          - `#353 <https://github.com/ansys/pyworkbench/pull/353>`_

        * - Chore: bump pytest from 9.1.0 to 9.1.1
          - `#354 <https://github.com/ansys/pyworkbench/pull/354>`_

        * - Chore: update flit-core requirement from <4,>=3.4 to >=3.4,<5
          - `#451 <https://github.com/ansys/pyworkbench/pull/451>`_

        * - Chore: bump numpydoc from 1.10.0 to 1.11.0
          - `#452 <https://github.com/ansys/pyworkbench/pull/452>`_

        * - Maintenance: Remove ansys-platform-instancemanagement dependency
          - `#480 <https://github.com/ansys/pyworkbench/pull/480>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Ci: use pyansys-ci-bot as committer
          - `#336 <https://github.com/ansys/pyworkbench/pull/336>`_

        * - Chore: bump ansys/actions from 10.3.0 to 10.3.1
          - `#342 <https://github.com/ansys/pyworkbench/pull/342>`_

        * - Chore: bump ansys/actions from 10.3.1 to 10.3.2
          - `#345 <https://github.com/ansys/pyworkbench/pull/345>`_

        * - Chore: bump actions/checkout from 6.0.2 to 6.0.3
          - `#350 <https://github.com/ansys/pyworkbench/pull/350>`_

        * - Chore: bump actions/checkout from 6.0.3 to 7.0.0
          - `#355 <https://github.com/ansys/pyworkbench/pull/355>`_

        * - Chore: bump ansys/actions/build-wheelhouse from 10.3.2 to 10.3.3
          - `#358 <https://github.com/ansys/pyworkbench/pull/358>`_

        * - Chore: bump ansys/actions/check-actions-security from 10.3.2 to 10.3.3
          - `#359 <https://github.com/ansys/pyworkbench/pull/359>`_

        * - Chore: bump ansys/actions/release-pypi-private from 10.3.2 to 10.3.3
          - `#360 <https://github.com/ansys/pyworkbench/pull/360>`_

        * - Chore: bump ansys/actions/doc-changelog from 10.3.2 to 10.3.3
          - `#361 <https://github.com/ansys/pyworkbench/pull/361>`_

        * - Chore: bump ansys/actions/code-style from 10.3.2 to 10.3.3
          - `#362 <https://github.com/ansys/pyworkbench/pull/362>`_

        * - Chore: bump ansys/actions/doc-deploy-dev from 10.3.2 to 10.3.3
          - `#363 <https://github.com/ansys/pyworkbench/pull/363>`_

        * - Chore: bump ansys/actions/doc-style from 10.3.2 to 10.3.3
          - `#364 <https://github.com/ansys/pyworkbench/pull/364>`_

        * - Chore: bump ansys/actions/doc-deploy-changelog from 10.3.2 to 10.3.3
          - `#365 <https://github.com/ansys/pyworkbench/pull/365>`_

        * - Chore: bump ansys/actions/release-github from 10.3.2 to 10.3.3
          - `#366 <https://github.com/ansys/pyworkbench/pull/366>`_

        * - Chore: bump ansys/actions/doc-deploy-stable from 10.3.2 to 10.3.3
          - `#367 <https://github.com/ansys/pyworkbench/pull/367>`_

        * - Chore: bump ansys/actions/check-vulnerabilities from 10.3.2 to 10.3.3
          - `#368 <https://github.com/ansys/pyworkbench/pull/368>`_

        * - Chore: bump ansys/actions/doc-build from 10.3.2 to 10.3.3
          - `#369 <https://github.com/ansys/pyworkbench/pull/369>`_

        * - Chore: bump ansys/actions/build-library from 10.3.2 to 10.3.3
          - `#370 <https://github.com/ansys/pyworkbench/pull/370>`_

        * - Chore: bump actions/labeler from 6.0.1 to 6.2.0
          - `#371 <https://github.com/ansys/pyworkbench/pull/371>`_

        * - Chore: bump ansys/actions/release-github from 10.3.3 to 10.3.4
          - `#372 <https://github.com/ansys/pyworkbench/pull/372>`_

        * - Chore: bump ansys/actions/doc-deploy-changelog from 10.3.3 to 10.3.4
          - `#373 <https://github.com/ansys/pyworkbench/pull/373>`_

        * - Chore: bump ansys/actions/doc-style from 10.3.3 to 10.3.4
          - `#374 <https://github.com/ansys/pyworkbench/pull/374>`_

        * - Chore: bump ansys/actions/check-vulnerabilities from 10.3.3 to 10.3.4
          - `#375 <https://github.com/ansys/pyworkbench/pull/375>`_

        * - Chore: bump ansys/actions/doc-changelog from 10.3.3 to 10.3.4
          - `#376 <https://github.com/ansys/pyworkbench/pull/376>`_

        * - Chore: bump ansys/actions/check-actions-security from 10.3.3 to 10.3.4
          - `#377 <https://github.com/ansys/pyworkbench/pull/377>`_

        * - Chore: bump ansys/actions/doc-build from 10.3.3 to 10.3.4
          - `#378 <https://github.com/ansys/pyworkbench/pull/378>`_

        * - Chore: bump ansys/actions/doc-deploy-dev from 10.3.3 to 10.3.4
          - `#379 <https://github.com/ansys/pyworkbench/pull/379>`_

        * - Chore: bump ansys/actions/release-pypi-private from 10.3.3 to 10.3.4
          - `#380 <https://github.com/ansys/pyworkbench/pull/380>`_

        * - Chore: bump ansys/actions/doc-deploy-stable from 10.3.3 to 10.3.4
          - `#381 <https://github.com/ansys/pyworkbench/pull/381>`_

        * - Chore: bump ansys/actions/code-style from 10.3.3 to 10.3.4
          - `#382 <https://github.com/ansys/pyworkbench/pull/382>`_

        * - Chore: bump ansys/actions/build-library from 10.3.3 to 10.3.4
          - `#383 <https://github.com/ansys/pyworkbench/pull/383>`_

        * - Chore: bump ansys/actions/build-wheelhouse from 10.3.3 to 10.3.4
          - `#384 <https://github.com/ansys/pyworkbench/pull/384>`_

        * - Chore: bump ansys/actions/doc-deploy-stable from 10.3.4 to 10.3.5
          - `#385 <https://github.com/ansys/pyworkbench/pull/385>`_

        * - Chore: bump ansys/actions/build-wheelhouse from 10.3.4 to 10.3.5
          - `#386 <https://github.com/ansys/pyworkbench/pull/386>`_

        * - Chore: bump actions/labeler from 6.2.0 to 7.0.0
          - `#387 <https://github.com/ansys/pyworkbench/pull/387>`_

        * - Chore: bump ansys/actions/doc-style from 10.3.4 to 10.3.5
          - `#388 <https://github.com/ansys/pyworkbench/pull/388>`_

        * - Chore: bump ansys/actions/doc-deploy-changelog from 10.3.4 to 10.3.5
          - `#389 <https://github.com/ansys/pyworkbench/pull/389>`_

        * - Chore: bump ansys/actions/release-pypi-private from 10.3.4 to 10.3.5
          - `#390 <https://github.com/ansys/pyworkbench/pull/390>`_

        * - Chore: bump ansys/actions/doc-deploy-dev from 10.3.4 to 10.3.5
          - `#391 <https://github.com/ansys/pyworkbench/pull/391>`_

        * - Chore: bump ansys/actions/code-style from 10.3.4 to 10.3.5
          - `#392 <https://github.com/ansys/pyworkbench/pull/392>`_

        * - Chore: bump ansys/actions/check-vulnerabilities from 10.3.4 to 10.3.5
          - `#393 <https://github.com/ansys/pyworkbench/pull/393>`_

        * - Chore: bump ansys/actions/release-github from 10.3.4 to 10.3.5
          - `#394 <https://github.com/ansys/pyworkbench/pull/394>`_

        * - Chore: bump ansys/actions/check-actions-security from 10.3.4 to 10.3.5
          - `#395 <https://github.com/ansys/pyworkbench/pull/395>`_

        * - Chore: bump ansys/actions/doc-changelog from 10.3.4 to 10.3.5
          - `#396 <https://github.com/ansys/pyworkbench/pull/396>`_

        * - Chore: bump actions/checkout from 7.0.0 to 7.0.1
          - `#397 <https://github.com/ansys/pyworkbench/pull/397>`_

        * - Chore: bump ansys/actions/doc-build from 10.3.4 to 10.3.5
          - `#398 <https://github.com/ansys/pyworkbench/pull/398>`_

        * - Chore: bump actions/setup-python from 6.2.0 to 7.0.0
          - `#399 <https://github.com/ansys/pyworkbench/pull/399>`_

        * - Chore: bump ansys/actions/build-library from 10.3.4 to 10.3.5
          - `#400 <https://github.com/ansys/pyworkbench/pull/400>`_

        * - Chore: bump pypa/gh-action-pypi-publish from 1.14.0 to 1.14.2
          - `#404 <https://github.com/ansys/pyworkbench/pull/404>`_

        * - Chore: bump ansys/actions/doc-deploy-stable from 10.3.5 to 10.3.6
          - `#406 <https://github.com/ansys/pyworkbench/pull/406>`_

        * - Chore: bump ansys/actions/build-library from 10.3.5 to 10.3.6
          - `#407 <https://github.com/ansys/pyworkbench/pull/407>`_

        * - Chore: bump ansys/actions/build-wheelhouse from 10.3.5 to 10.3.6
          - `#408 <https://github.com/ansys/pyworkbench/pull/408>`_

        * - Chore: bump ansys/actions/check-vulnerabilities from 10.3.5 to 10.3.6
          - `#409 <https://github.com/ansys/pyworkbench/pull/409>`_

        * - Chore: bump ansys/actions/doc-build from 10.3.5 to 10.3.6
          - `#410 <https://github.com/ansys/pyworkbench/pull/410>`_

        * - Chore: bump ansys/actions/doc-changelog from 10.3.5 to 10.3.6
          - `#411 <https://github.com/ansys/pyworkbench/pull/411>`_

        * - Chore: bump ansys/actions/check-actions-security from 10.3.5 to 10.3.6
          - `#412 <https://github.com/ansys/pyworkbench/pull/412>`_

        * - Chore: bump ansys/actions/doc-style from 10.3.5 to 10.3.6
          - `#413 <https://github.com/ansys/pyworkbench/pull/413>`_

        * - Chore: bump ansys/actions/doc-deploy-changelog from 10.3.5 to 10.3.6
          - `#414 <https://github.com/ansys/pyworkbench/pull/414>`_

        * - Chore: bump ansys/actions/doc-deploy-dev from 10.3.5 to 10.3.6
          - `#415 <https://github.com/ansys/pyworkbench/pull/415>`_

        * - Chore: bump ansys/actions/code-style from 10.3.5 to 10.3.6
          - `#417 <https://github.com/ansys/pyworkbench/pull/417>`_

        * - Chore: bump ansys/actions/release-pypi-private from 10.3.5 to 10.3.6
          - `#418 <https://github.com/ansys/pyworkbench/pull/418>`_

        * - Chore: bump ansys/actions/release-github from 10.3.5 to 10.3.6
          - `#419 <https://github.com/ansys/pyworkbench/pull/419>`_

        * - Chore: bump ansys/actions/release-github from 10.3.6 to 11.0.0
          - `#420 <https://github.com/ansys/pyworkbench/pull/420>`_

        * - Chore: bump ansys/actions/doc-deploy-dev from 10.3.6 to 11.0.0
          - `#421 <https://github.com/ansys/pyworkbench/pull/421>`_

        * - Chore: bump ansys/actions/doc-build from 10.3.6 to 11.0.0
          - `#422 <https://github.com/ansys/pyworkbench/pull/422>`_

        * - Chore: bump ansys/actions/build-library from 10.3.6 to 11.0.0
          - `#423 <https://github.com/ansys/pyworkbench/pull/423>`_

        * - Chore: bump ansys/actions/doc-style from 10.3.6 to 11.0.0
          - `#424 <https://github.com/ansys/pyworkbench/pull/424>`_

        * - Chore: bump ansys/actions/doc-style from 11.0.0 to 11.0.1
          - `#425 <https://github.com/ansys/pyworkbench/pull/425>`_

        * - Chore: bump ansys/actions/build-library from 11.0.0 to 11.0.1
          - `#426 <https://github.com/ansys/pyworkbench/pull/426>`_

        * - Chore: bump ansys/actions/release-pypi-private from 10.3.6 to 11.0.1
          - `#427 <https://github.com/ansys/pyworkbench/pull/427>`_

        * - Chore: bump ansys/actions/doc-deploy-changelog from 10.3.6 to 11.0.1
          - `#428 <https://github.com/ansys/pyworkbench/pull/428>`_

        * - Chore: bump ansys/actions/check-vulnerabilities from 10.3.6 to 11.0.1
          - `#429 <https://github.com/ansys/pyworkbench/pull/429>`_

        * - Chore: bump ansys/actions/release-github from 11.0.0 to 11.0.3
          - `#431 <https://github.com/ansys/pyworkbench/pull/431>`_

        * - Chore: bump ansys/actions/doc-changelog from 10.3.6 to 11.0.3
          - `#432 <https://github.com/ansys/pyworkbench/pull/432>`_

        * - Chore: bump ansys/actions/build-wheelhouse from 10.3.6 to 11.0.3
          - `#433 <https://github.com/ansys/pyworkbench/pull/433>`_

        * - Chore: bump ansys/actions/doc-deploy-stable from 10.3.6 to 11.0.3
          - `#434 <https://github.com/ansys/pyworkbench/pull/434>`_

        * - Chore: bump ansys/actions/doc-build from 11.0.0 to 11.0.3
          - `#435 <https://github.com/ansys/pyworkbench/pull/435>`_

        * - Chore: bump ansys/actions/code-style from 10.3.6 to 11.0.3
          - `#437 <https://github.com/ansys/pyworkbench/pull/437>`_

        * - Chore: bump ansys/actions/build-library from 11.0.1 to 11.0.3
          - `#438 <https://github.com/ansys/pyworkbench/pull/438>`_

        * - Chore: bump ansys/actions/check-vulnerabilities from 11.0.1 to 11.0.3
          - `#439 <https://github.com/ansys/pyworkbench/pull/439>`_

        * - Chore: bump ansys/actions/check-actions-security from 10.3.6 to 11.0.3
          - `#440 <https://github.com/ansys/pyworkbench/pull/440>`_

        * - Chore: bump ansys/actions/doc-style from 11.0.1 to 11.0.3
          - `#441 <https://github.com/ansys/pyworkbench/pull/441>`_

        * - Chore: bump ansys/actions/release-pypi-private from 11.0.1 to 11.0.3
          - `#442 <https://github.com/ansys/pyworkbench/pull/442>`_

        * - Chore: bump ansys/actions/doc-deploy-dev from 11.0.0 to 11.0.3
          - `#443 <https://github.com/ansys/pyworkbench/pull/443>`_

        * - Chore: bump ansys/actions/doc-deploy-changelog from 11.0.1 to 11.0.3
          - `#444 <https://github.com/ansys/pyworkbench/pull/444>`_

        * - Chore: bump ansys/actions/doc-deploy-stable from 11.0.3 to 11.0.4
          - `#445 <https://github.com/ansys/pyworkbench/pull/445>`_

        * - Chore: bump ansys/actions/doc-deploy-dev from 11.0.3 to 11.0.4
          - `#446 <https://github.com/ansys/pyworkbench/pull/446>`_

        * - Chore: bump ansys/actions/release-github from 11.0.3 to 11.0.4
          - `#447 <https://github.com/ansys/pyworkbench/pull/447>`_

        * - Chore: bump ansys/actions/build-library from 11.0.3 to 11.0.4
          - `#448 <https://github.com/ansys/pyworkbench/pull/448>`_

        * - Chore: bump ansys/actions/check-vulnerabilities from 11.0.3 to 11.0.8
          - `#449 <https://github.com/ansys/pyworkbench/pull/449>`_

        * - Chore: bump ansys/actions/doc-deploy-stable from 11.0.4 to 11.0.8
          - `#455 <https://github.com/ansys/pyworkbench/pull/455>`_

        * - Chore: bump ansys/actions/check-actions-security from 11.0.3 to 11.0.8
          - `#456 <https://github.com/ansys/pyworkbench/pull/456>`_

        * - Chore: bump ansys/actions/doc-style from 11.0.3 to 11.0.8
          - `#457 <https://github.com/ansys/pyworkbench/pull/457>`_

        * - Chore: bump ansys/actions/doc-changelog from 11.0.3 to 11.0.8
          - `#458 <https://github.com/ansys/pyworkbench/pull/458>`_

        * - Chore: bump ansys/actions/build-library from 11.0.4 to 11.0.8
          - `#459 <https://github.com/ansys/pyworkbench/pull/459>`_

        * - Chore: bump ansys/actions/release-github from 11.0.4 to 11.0.8
          - `#461 <https://github.com/ansys/pyworkbench/pull/461>`_

        * - Chore: bump ansys/actions/build-wheelhouse from 11.0.3 to 11.0.8
          - `#462 <https://github.com/ansys/pyworkbench/pull/462>`_

        * - Chore: bump ansys/actions/doc-build from 11.0.3 to 11.0.8
          - `#463 <https://github.com/ansys/pyworkbench/pull/463>`_

        * - Chore: bump ansys/actions/doc-deploy-changelog from 11.0.3 to 11.0.8
          - `#464 <https://github.com/ansys/pyworkbench/pull/464>`_

        * - Chore: bump ansys/actions/code-style from 11.0.3 to 11.0.8
          - `#465 <https://github.com/ansys/pyworkbench/pull/465>`_

        * - Chore: bump ansys/actions/release-pypi-private from 11.0.3 to 11.0.8
          - `#467 <https://github.com/ansys/pyworkbench/pull/467>`_

        * - Chore: bump ansys/actions/doc-deploy-dev from 11.0.4 to 11.0.8
          - `#468 <https://github.com/ansys/pyworkbench/pull/468>`_

        * - Chore: bump the actions group with 2 updates
          - `#470 <https://github.com/ansys/pyworkbench/pull/470>`_

        * - Ci: Freeze hook versions in the \`\`.pre-commit-config.yaml\`\` file
          - `#489 <https://github.com/ansys/pyworkbench/pull/489>`_


  .. tab-item:: Test

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: Update missing or outdated files
          - `#454 <https://github.com/ansys/pyworkbench/pull/454>`_

        * - Avoid secondary exception during shutdown
          - `#496 <https://github.com/ansys/pyworkbench/pull/496>`_


`0.14.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.14.0>`_ - May 06, 2026
====================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: bump pytest from 9.0.2 to 9.0.3
          - `#332 <https://github.com/ansys/pyworkbench/pull/332>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: update CHANGELOG for v0.13.0
          - `#324 <https://github.com/ansys/pyworkbench/pull/324>`_

        * - Bump version to 0.14
          - `#325 <https://github.com/ansys/pyworkbench/pull/325>`_

        * - Chore: bump pypa/gh-action-pypi-publish from 1.13.0 to 1.14.0
          - `#328 <https://github.com/ansys/pyworkbench/pull/328>`_

        * - Chore: Update license metadata in pyproject.toml
          - `#330 <https://github.com/ansys/pyworkbench/pull/330>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Fli/still support python 310
          - `#334 <https://github.com/ansys/pyworkbench/pull/334>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: bump ansys/actions from 10.2.5 to 10.2.12
          - `#329 <https://github.com/ansys/pyworkbench/pull/329>`_

        * - Chore: bump actions/upload-artifact from 7.0.0 to 7.0.1
          - `#331 <https://github.com/ansys/pyworkbench/pull/331>`_


`0.13.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.13.0>`_ - April 05, 2026
======================================================================================

.. tab-set::


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: update CHANGELOG for v0.12.0
          - `#320 <https://github.com/ansys/pyworkbench/pull/320>`_

        * - Bump it to version 0.13
          - `#321 <https://github.com/ansys/pyworkbench/pull/321>`_

        * - Use ansys-api-workbench 0.3
          - `#322 <https://github.com/ansys/pyworkbench/pull/322>`_


`0.12.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.12.0>`_ - April 05, 2026
======================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Support python 3.14
          - `#308 <https://github.com/ansys/pyworkbench/pull/308>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: bump bandit from 1.9.2 to 1.9.3
          - `#292 <https://github.com/ansys/pyworkbench/pull/292>`_

        * - Chore: update CHANGELOG for v0.11.0
          - `#297 <https://github.com/ansys/pyworkbench/pull/297>`_

        * - Fix: remove usage of ansys-tools-path
          - `#298 <https://github.com/ansys/pyworkbench/pull/298>`_

        * - Bump it to 0.12
          - `#299 <https://github.com/ansys/pyworkbench/pull/299>`_

        * - Chore: Update missing or outdated files
          - `#300 <https://github.com/ansys/pyworkbench/pull/300>`_

        * - Docs: Update \`\`CONTRIBUTORS.md\`\` with the latest contributors
          - `#301 <https://github.com/ansys/pyworkbench/pull/301>`_

        * - Chore: add dependabot cooldown settings
          - `#302 <https://github.com/ansys/pyworkbench/pull/302>`_

        * - Chore: bump actions/download-artifact from 7.0.0 to 8.0.0
          - `#306 <https://github.com/ansys/pyworkbench/pull/306>`_

        * - Pin workflow actions
          - `#307 <https://github.com/ansys/pyworkbench/pull/307>`_

        * - Chore: bump actions/upload-artifact from 6.0.0 to 7.0.0
          - `#309 <https://github.com/ansys/pyworkbench/pull/309>`_

        * - Chore: bump bandit from 1.9.3 to 1.9.4
          - `#310 <https://github.com/ansys/pyworkbench/pull/310>`_

        * - Chore: bump ansys-sphinx-theme[autoapi] from 1.7.0 to 1.7.1
          - `#311 <https://github.com/ansys/pyworkbench/pull/311>`_

        * - Chore: bump actions-ecosystem/action-add-labels from 1.1.0 to 1.1.3
          - `#313 <https://github.com/ansys/pyworkbench/pull/313>`_

        * - Chore: bump actions/download-artifact from 8.0.0 to 8.0.1
          - `#316 <https://github.com/ansys/pyworkbench/pull/316>`_

        * - Chore: bump ansys-sphinx-theme from 1.7.1 to 1.7.2
          - `#317 <https://github.com/ansys/pyworkbench/pull/317>`_

        * - Chore: bump pytest-cov from 7.0.0 to 7.1.0
          - `#318 <https://github.com/ansys/pyworkbench/pull/318>`_

        * - Correct ansys-api-workbench name
          - `#319 <https://github.com/ansys/pyworkbench/pull/319>`_


`0.11.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.11.0>`_ - January 28, 2026
========================================================================================

.. tab-set::


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: update CHANGELOG for v0.10.0
          - `#285 <https://github.com/ansys/pyworkbench/pull/285>`_

        * - Bump version after release 0.10
          - `#286 <https://github.com/ansys/pyworkbench/pull/286>`_

        * - Chore: bump actions/upload-artifact from 5 to 6
          - `#287 <https://github.com/ansys/pyworkbench/pull/287>`_

        * - Chore: bump actions/download-artifact from 6.0.0 to 7.0.0
          - `#288 <https://github.com/ansys/pyworkbench/pull/288>`_

        * - Update copyright year
          - `#291 <https://github.com/ansys/pyworkbench/pull/291>`_

        * - Version argument is optional
          - `#293 <https://github.com/ansys/pyworkbench/pull/293>`_

        * - User can specify port when launching WB
          - `#294 <https://github.com/ansys/pyworkbench/pull/294>`_

        * - Chore: bump ansys-sphinx-theme[autoapi] from 1.6.4 to 1.7.0
          - `#295 <https://github.com/ansys/pyworkbench/pull/295>`_

        * - Version check must be done after version identification
          - `#296 <https://github.com/ansys/pyworkbench/pull/296>`_


`0.10.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.10.0>`_ - December 12, 2025
=========================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - chore: bump ansys-sphinx-theme[autoapi] from 1.3.3 to 1.4.4
          - `#214 <https://github.com/ansys/pyworkbench/pull/214>`_

        * - bump to 0.10.dev0
          - `#216 <https://github.com/ansys/pyworkbench/pull/216>`_

        * - chore: bump ansys-sphinx-theme[autoapi] from 1.4.4 to 1.4.5
          - `#220 <https://github.com/ansys/pyworkbench/pull/220>`_

        * - chore: bump ansys-sphinx-theme[autoapi] from 1.4.5 to 1.5.0
          - `#221 <https://github.com/ansys/pyworkbench/pull/221>`_

        * - chore: bump bandit from 1.8.3 to 1.8.6
          - `#234 <https://github.com/ansys/pyworkbench/pull/234>`_

        * - chore: bump ansys-sphinx-theme[autoapi] from 1.5.0 to 1.6.0
          - `#241 <https://github.com/ansys/pyworkbench/pull/241>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - Chore: bump ansys/actions from 9 to 10
          - `#223 <https://github.com/ansys/pyworkbench/pull/223>`_

        * - Chore: bump actions/download-artifact from 4.3.0 to 5.0.0
          - `#236 <https://github.com/ansys/pyworkbench/pull/236>`_

        * - remote-connection server API changed.
          - `#237 <https://github.com/ansys/pyworkbench/pull/237>`_

        * - Chore: bump actions/checkout from 4 to 5
          - `#239 <https://github.com/ansys/pyworkbench/pull/239>`_

        * - Docs: update ``html_context`` with PyAnsys tags
          - `#240 <https://github.com/ansys/pyworkbench/pull/240>`_

        * - Chore: bump safety from 3.3.0 to 3.6.1
          - `#242 <https://github.com/ansys/pyworkbench/pull/242>`_

        * - Chore: bump actions/setup-python from 5 to 6
          - `#244 <https://github.com/ansys/pyworkbench/pull/244>`_

        * - Chore: bump pytest from 8.3.5 to 8.4.2
          - `#245 <https://github.com/ansys/pyworkbench/pull/245>`_

        * - Chore: bump pytest-cov from 6.1.1 to 7.0.0
          - `#247 <https://github.com/ansys/pyworkbench/pull/247>`_

        * - Add SECURITY.md
          - `#248 <https://github.com/ansys/pyworkbench/pull/248>`_

        * - Fli/add server version handling
          - `#249 <https://github.com/ansys/pyworkbench/pull/249>`_

        * - Chore: bump actions/labeler from 5 to 6
          - `#251 <https://github.com/ansys/pyworkbench/pull/251>`_

        * - Chore: bump ansys-sphinx-theme[autoapi] from 1.6.0 to 1.6.1
          - `#252 <https://github.com/ansys/pyworkbench/pull/252>`_

        * - Chore: bump numpydoc from 1.8.0 to 1.9.0
          - `#253 <https://github.com/ansys/pyworkbench/pull/253>`_

        * - Fli/handle api change for remote connection
          - `#254 <https://github.com/ansys/pyworkbench/pull/254>`_, `#260 <https://github.com/ansys/pyworkbench/pull/260>`_, `#269 <https://github.com/ansys/pyworkbench/pull/269>`_

        * - Chore: bump safety from 3.6.1 to 3.6.2
          - `#256 <https://github.com/ansys/pyworkbench/pull/256>`_

        * - Fix: general improvements and errors on subprocess calls
          - `#257 <https://github.com/ansys/pyworkbench/pull/257>`_

        * - Try adding security check
          - `#259 <https://github.com/ansys/pyworkbench/pull/259>`_

        * - Feat: vulnerability check
          - `#261 <https://github.com/ansys/pyworkbench/pull/261>`_

        * - Chore: bump peter-evans/create-or-update-comment from 4 to 5
          - `#263 <https://github.com/ansys/pyworkbench/pull/263>`_

        * - Chore: bump ansys-sphinx-theme[autoapi] from 1.6.1 to 1.6.3
          - `#264 <https://github.com/ansys/pyworkbench/pull/264>`_

        * - Chore: bump actions/download-artifact from 5.0.0 to 6.0.0
          - `#265 <https://github.com/ansys/pyworkbench/pull/265>`_

        * - Chore: bump actions/upload-artifact from 4 to 5
          - `#266 <https://github.com/ansys/pyworkbench/pull/266>`_

        * - Chore: Update missing or outdated files
          - `#267 <https://github.com/ansys/pyworkbench/pull/267>`_

        * - Chore: bump safety from 3.6.2 to 3.7.0
          - `#270 <https://github.com/ansys/pyworkbench/pull/270>`_

        * - Chore: bump pytest from 8.4.2 to 9.0.1
          - `#272 <https://github.com/ansys/pyworkbench/pull/272>`_

        * - Chore: bump bandit from 1.8.6 to 1.9.1
          - `#273 <https://github.com/ansys/pyworkbench/pull/273>`_

        * - Chore: bump actions/checkout from 5 to 6
          - `#274 <https://github.com/ansys/pyworkbench/pull/274>`_

        * - Chore: bump bandit from 1.9.1 to 1.9.2
          - `#276 <https://github.com/ansys/pyworkbench/pull/276>`_

        * - Docs: fix typo in CONTRIBUTING.md
          - `#279 <https://github.com/ansys/pyworkbench/pull/279>`_

        * - Chore: bump numpydoc from 1.9.0 to 1.10.0
          - `#280 <https://github.com/ansys/pyworkbench/pull/280>`_

        * - Docs: Update \`\`CONTRIBUTORS.md\`\` with the latest contributors
          - `#281 <https://github.com/ansys/pyworkbench/pull/281>`_

        * - Chore: bump pytest from 9.0.1 to 9.0.2
          - `#282 <https://github.com/ansys/pyworkbench/pull/282>`_

        * - Chore: bump ansys-sphinx-theme[autoapi] from 1.6.3 to 1.6.4
          - `#284 <https://github.com/ansys/pyworkbench/pull/284>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - chore: update CHANGELOG for v0.9.0
          - `#215 <https://github.com/ansys/pyworkbench/pull/215>`_

        * - docs: revert cheatsheet in docs
          - `#217 <https://github.com/ansys/pyworkbench/pull/217>`_

        * - docs: improve install instructions by adding pypi install
          - `#219 <https://github.com/ansys/pyworkbench/pull/219>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - chore: bump pypa/gh-action-pypi-publish from 1.12.4 to 1.13.0
          - `#243 <https://github.com/ansys/pyworkbench/pull/243>`_

        * - Fli/handle api change for remote connection
          - `#277 <https://github.com/ansys/pyworkbench/pull/277>`_


`0.9.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.9.0>`_ - May 15, 2025
==================================================================================

.. tab-set::


  .. tab-item:: Dependencies

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - bump version to 0.9.dev0
          - `#191 <https://github.com/ansys/pyworkbench/pull/191>`_

        * - chore: bump bandit from 1.8.2 to 1.8.3
          - `#192 <https://github.com/ansys/pyworkbench/pull/192>`_

        * - chore: bump sphinx-autodoc-typehints from 3.0.1 to 3.1.0
          - `#193 <https://github.com/ansys/pyworkbench/pull/193>`_

        * - chore: bump sphinx from 8.1.3 to 8.2.0
          - `#194 <https://github.com/ansys/pyworkbench/pull/194>`_

        * - chore: bump ansys-sphinx-theme[autoapi] from 1.2.7 to 1.3.2
          - `#195 <https://github.com/ansys/pyworkbench/pull/195>`_

        * - chore: bump sphinx from 8.2.0 to 8.2.1
          - `#196 <https://github.com/ansys/pyworkbench/pull/196>`_

        * - chore: bump sphinx from 8.2.1 to 8.2.3
          - `#197 <https://github.com/ansys/pyworkbench/pull/197>`_

        * - chore: bump pytest from 8.3.4 to 8.3.5
          - `#198 <https://github.com/ansys/pyworkbench/pull/198>`_

        * - chore: bump ansys-sphinx-theme[autoapi] from 1.3.2 to 1.3.3
          - `#202 <https://github.com/ansys/pyworkbench/pull/202>`_

        * - chore: bump pytest-cov from 6.0.0 to 6.1.1
          - `#207 <https://github.com/ansys/pyworkbench/pull/207>`_


  .. tab-item:: Miscellaneous

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - allow user to specify port to use for pymechanical
          - `#201 <https://github.com/ansys/pyworkbench/pull/201>`_


  .. tab-item:: Documentation

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - chore: update CHANGELOG for v0.8.0
          - `#190 <https://github.com/ansys/pyworkbench/pull/190>`_

        * - docs: remove .tex file from cheatsheet dir
          - `#200 <https://github.com/ansys/pyworkbench/pull/200>`_

        * - support launching pywb on linux
          - `#209 <https://github.com/ansys/pyworkbench/pull/209>`_

        * - python version support: drop 3.9 and add 3.13; bump ansys/action to 9
          - `#213 <https://github.com/ansys/pyworkbench/pull/213>`_


  .. tab-item:: Maintenance

    .. list-table::
        :header-rows: 0
        :widths: auto

        * - docs: Update ``CONTRIBUTORS.md`` with the latest contributors
          - `#206 <https://github.com/ansys/pyworkbench/pull/206>`_


`0.8.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.8.0>`_ - 2025-02-14
================================================================================

Added
^^^^^

- feat: add cheatsheet `#169 <https://github.com/ansys/pyworkbench/pull/169>`_
- PyWB Cheatsheet reviewed and corrected `#172 <https://github.com/ansys/pyworkbench/pull/172>`_


Fixed
^^^^^

- fix: contributors file `#153 <https://github.com/ansys/pyworkbench/pull/153>`_
- fix: use title case in CONTRIBUTORS.md `#161 <https://github.com/ansys/pyworkbench/pull/161>`_
- FIX: Minor typo correction `#185 <https://github.com/ansys/pyworkbench/pull/185>`_


Dependencies
^^^^^^^^^^^^

- chore: bump safety from 3.2.8 to 3.2.9 `#149 <https://github.com/ansys/pyworkbench/pull/149>`_
- chore: bump safety from 3.2.9 to 3.2.10 `#150 <https://github.com/ansys/pyworkbench/pull/150>`_
- chore: bump pytest-cov from 5.0.0 to 6.0.0 `#151 <https://github.com/ansys/pyworkbench/pull/151>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.1.7 to 1.2.0 `#152 <https://github.com/ansys/pyworkbench/pull/152>`_
- chore: bump safety from 3.2.10 to 3.2.11 `#154 <https://github.com/ansys/pyworkbench/pull/154>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.2.0 to 1.2.1 `#155 <https://github.com/ansys/pyworkbench/pull/155>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.2.1 to 1.2.2 `#157 <https://github.com/ansys/pyworkbench/pull/157>`_
- chore: bump bandit from 1.7.10 to 1.8.0 `#160 <https://github.com/ansys/pyworkbench/pull/160>`_
- chore: bump pytest from 8.3.3 to 8.3.4 `#162 <https://github.com/ansys/pyworkbench/pull/162>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.2.2 to 1.2.3 `#164 <https://github.com/ansys/pyworkbench/pull/164>`_
- chore: bump safety from 3.2.11 to 3.2.13 `#166 <https://github.com/ansys/pyworkbench/pull/166>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.2.3 to 1.2.4 `#173 <https://github.com/ansys/pyworkbench/pull/173>`_
- chore: bump safety from 3.2.13 to 3.2.14 `#174 <https://github.com/ansys/pyworkbench/pull/174>`_
- chore: bump sphinx-autodoc-typehints from 2.5.0 to 3.0.0 `#177 <https://github.com/ansys/pyworkbench/pull/177>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.2.4 to 1.2.6 `#180 <https://github.com/ansys/pyworkbench/pull/180>`_
- chore: bump bandit from 1.8.0 to 1.8.2 `#181 <https://github.com/ansys/pyworkbench/pull/181>`_
- chore: bump sphinx-autodoc-typehints from 3.0.0 to 3.0.1 `#183 <https://github.com/ansys/pyworkbench/pull/183>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.2.6 to 1.2.7 `#186 <https://github.com/ansys/pyworkbench/pull/186>`_
- chore: bump safety from 3.2.14 to 3.3.0 `#189 <https://github.com/ansys/pyworkbench/pull/189>`_


Miscellaneous
^^^^^^^^^^^^^

- close the current project on exit `#159 <https://github.com/ansys/pyworkbench/pull/159>`_


Documentation
^^^^^^^^^^^^^

- chore: update CHANGELOG for v0.7.0 `#147 <https://github.com/ansys/pyworkbench/pull/147>`_
- bump version to 0.8 `#148 <https://github.com/ansys/pyworkbench/pull/148>`_
- DOC: Update docs with new pymechanical api `#165 <https://github.com/ansys/pyworkbench/pull/165>`_
- Fli/improve archive download `#170 <https://github.com/ansys/pyworkbench/pull/170>`_
- doc: include library artifacts `#179 <https://github.com/ansys/pyworkbench/pull/179>`_

`0.7.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.7.0>`_ - 2024-10-23
================================================================================

Changed
^^^^^^^

- chore: update CHANGELOG for v0.6.0 `#114 <https://github.com/ansys/pyworkbench/pull/114>`_
- maint: migrate to ansys sphinx theme 1.0.9 `#121 <https://github.com/ansys/pyworkbench/pull/121>`_


Fixed
^^^^^

- fix: update cicd for bot secrets `#136 <https://github.com/ansys/pyworkbench/pull/136>`_


Dependencies
^^^^^^^^^^^^

- chore: bump bandit from 1.7.8 to 1.7.9 `#90 <https://github.com/ansys/pyworkbench/pull/90>`_
- chore: bump pytest from 8.2.2 to 8.3.1 `#106 <https://github.com/ansys/pyworkbench/pull/106>`_
- chore: bump sphinx from 7.4.6 to 7.4.7 `#107 <https://github.com/ansys/pyworkbench/pull/107>`_
- chore: bump ansys/actions from 6 to 7 `#109 <https://github.com/ansys/pyworkbench/pull/109>`_
- bump version to 0.7.dev0 `#115 <https://github.com/ansys/pyworkbench/pull/115>`_
- chore: bump numpydoc from 1.7.0 to 1.8.0 `#120 <https://github.com/ansys/pyworkbench/pull/120>`_
- chore: bump ansys-sphinx-theme[autoapi] from 0.16.6 to 1.0.10 `#122 <https://github.com/ansys/pyworkbench/pull/122>`_
- chore: bump safety from 3.2.4 to 3.2.7 `#123 <https://github.com/ansys/pyworkbench/pull/123>`_
- chore: bump sphinx from 7.4.7 to 8.0.2 `#124 <https://github.com/ansys/pyworkbench/pull/124>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.0.10 to 1.0.11 `#125 <https://github.com/ansys/pyworkbench/pull/125>`_
- chore: bump bandit from 1.7.9 to 1.7.10 `#126 <https://github.com/ansys/pyworkbench/pull/126>`_
- chore: bump pytest from 8.3.1 to 8.3.3 `#128 <https://github.com/ansys/pyworkbench/pull/128>`_
- chore: bump safety from 3.2.7 to 3.2.8 `#129 <https://github.com/ansys/pyworkbench/pull/129>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.0.11 to 1.1.1 `#130 <https://github.com/ansys/pyworkbench/pull/130>`_
- chore: bump sphinx-autodoc-typehints from 2.2.0 to 2.5.0 `#134 <https://github.com/ansys/pyworkbench/pull/134>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.1.1 to 1.1.3 `#137 <https://github.com/ansys/pyworkbench/pull/137>`_
- chore: bump sphinx from 8.0.2 to 8.1.0 `#138 <https://github.com/ansys/pyworkbench/pull/138>`_
- chore: bump sphinx from 8.1.0 to 8.1.3 `#140 <https://github.com/ansys/pyworkbench/pull/140>`_
- chore: bump ansys-sphinx-theme[autoapi] from 1.1.3 to 1.1.7 `#146 <https://github.com/ansys/pyworkbench/pull/146>`_


Miscellaneous
^^^^^^^^^^^^^

- support launching workbench in non-UI mode `#118 <https://github.com/ansys/pyworkbench/pull/118>`_
- update argument name for UI mode `#119 <https://github.com/ansys/pyworkbench/pull/119>`_
- try fixing accept.txt file `#135 <https://github.com/ansys/pyworkbench/pull/135>`_


Documentation
^^^^^^^^^^^^^

- support variables in script; change argument release to version `#143 <https://github.com/ansys/pyworkbench/pull/143>`_
- support downloading project archive; suppress console window `#145 <https://github.com/ansys/pyworkbench/pull/145>`_

`0.6.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.6.0>`_ - 2024-08-16
================================================================================

Changed
^^^^^^^

- chore: update CHANGELOG for v0.5.0 `#111 <https://github.com/ansys/pyworkbench/pull/111>`_


Dependencies
^^^^^^^^^^^^

- bump version to 0.6.dev0 `#112 <https://github.com/ansys/pyworkbench/pull/112>`_


Miscellaneous
^^^^^^^^^^^^^

- fix example repo URL; add server release requirement in doc `#113 <https://github.com/ansys/pyworkbench/pull/113>`_

`0.5.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.5.0>`_ - 2024-08-15
================================================================================

Changed
^^^^^^^

- chore: update CHANGELOG for v0.4.0 `#87 <https://github.com/ansys/pyworkbench/pull/87>`_


Fixed
^^^^^

- docs: update docs links and `check-swicher` `#89 <https://github.com/ansys/pyworkbench/pull/89>`_
- fix: make `WMI` windows only dependency `#105 <https://github.com/ansys/pyworkbench/pull/105>`_


Dependencies
^^^^^^^^^^^^

- chore: bump ansys-sphinx-theme[autoapi] from 0.16.5 to 0.16.6 `#94 <https://github.com/ansys/pyworkbench/pull/94>`_
- chore: bump sphinx-autodoc-typehints from 2.1.1 to 2.2.0 `#95 <https://github.com/ansys/pyworkbench/pull/95>`_
- chore: bump safety from 3.2.3 to 3.2.4 `#98 <https://github.com/ansys/pyworkbench/pull/98>`_


Miscellaneous
^^^^^^^^^^^^^

- fix some doc mistakes `#91 <https://github.com/ansys/pyworkbench/pull/91>`_

`0.4.0 <https://github.com/ansys/pyworkbench/releases/tag/v0.4.0>`_ - 2024-06-12
================================================================================

Added
^^^^^

- tests: add the basic units tests `#79 <https://github.com/ansys/pyworkbench/pull/79>`_


Changed
^^^^^^^

- ci: update the release workflow to trusted publishers `#71 <https://github.com/ansys/pyworkbench/pull/71>`_


Fixed
^^^^^

- fix: update ``ci-cd`` and repo url `#68 <https://github.com/ansys/pyworkbench/pull/68>`_
- docs: improve docstring and api reference `#69 <https://github.com/ansys/pyworkbench/pull/69>`_


Dependencies
^^^^^^^^^^^^

- doc: update documentation to match PyAnsys standards `#63 <https://github.com/ansys/pyworkbench/pull/63>`_
- docs: update the common pyansys documents `#64 <https://github.com/ansys/pyworkbench/pull/64>`_
- MAINT: bump ansys-sphinx-theme[autoapi] from 0.16.4 to 0.16.5 `#73 <https://github.com/ansys/pyworkbench/pull/73>`_
- MAINT: bump sphinx-autodoc-typehints from 2.1.0 to 2.1.1 `#75 <https://github.com/ansys/pyworkbench/pull/75>`_
- chore: bump safety from 3.2.0 to 3.2.1 `#77 <https://github.com/ansys/pyworkbench/pull/77>`_
- chore: bump pytest from 8.2.1 to 8.2.2 `#82 <https://github.com/ansys/pyworkbench/pull/82>`_
- chore: bump safety from 3.2.1 to 3.2.3 `#84 <https://github.com/ansys/pyworkbench/pull/84>`_
- chore: update api version `#86 <https://github.com/ansys/pyworkbench/pull/86>`_


Miscellaneous
^^^^^^^^^^^^^

- feat: adding API for connecting to a running server `#80 <https://github.com/ansys/pyworkbench/pull/80>`_
- doc: technical review `#81 <https://github.com/ansys/pyworkbench/pull/81>`_
- Overall review based on skimming the doc `#83 <https://github.com/ansys/pyworkbench/pull/83>`_

.. vale on
