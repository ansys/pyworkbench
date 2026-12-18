Install PyWorkbench locally in Linux
####################################

This page explains how to install PyWorkbench locally on a Linux platform.

.. note::

    The following instructions assume that you have a local installation of Workbench with a
    valid license.

There are two ways to install PyWorkbench on Linux:

* `Install from PyPI <https://pypi.org/project/ansys-workbench-core/>`_
* `Download artifacts <https://github.com/ansys/pyworkbench/releases/>`_


Install from PyPI
=================

PyWorkbench is available on the `Python Package Index (PyPI) <https://pypi.org/project/ansys-workbench/>`_.
You can install PyWorkbench using this `pip <https://pypi.org/project/pip/>`_ command:

.. code-block:: shell

  python -m pip install ansys-workbench-core

Verify the installation by running this code:

.. code-block:: python

    from ansys.workbench.core import launch_workbench

    launch_workbench()


Download artifacts
==================

Start by downloading PyWorkbench wheel or source artifacts for Linux. Wheel artifacts
are the preferred option for installing PyWorkbench.

.. vale Vale.Spelling = NO

.. jinja:: artifacts

    .. tab-set::
        :sync-group: artifacts

        .. tab-item:: **Wheels download**
            :sync: wheels

            Wheel artifacts for installing PyWorkbench:

            .. list-table::
                :widths: auto

                * - **Artifact**
                  - `{{ wheels }} <../../_static/artifacts/{{ wheels }}>`_
                * - **Size**
                  - {{ wheels_size }}
                * - **SHA-256**
                  - {{ wheels_hash }}

        .. tab-item:: **Source download**
            :sync: source

            Source distribution for installing PyWorkbench:

            .. list-table::
                :widths: auto

                * - **Artifact**
                  - `{{ source }} <../../_static/artifacts/{{ source }}>`_
                * - **Size**
                  - {{ source_size }}
                * - **SHA-256**
                  - {{ source_hash }}

.. vale Vale.Spelling = YES

Install artifacts
=================

Install Linux artifacts by using the `pip <https://pypi.org/project/pip/>`_ command:

.. jinja:: artifacts

    .. tab-set::
        :sync-group: artifacts

        .. tab-item:: **Wheels install**
            :sync: wheels

            .. code-block:: text

                python -m pip install {{ wheels }}

        .. tab-item:: **Source install**
            :sync: source

            .. code-block:: text

                python -m pip install {{ source }}

Verify installation
===================

Verify a successful installation of PyWorkbench by running this code:

.. jinja::

    .. code-block:: python

        from ansys.workbench.core import launch_workbench

        launch_workbench()
