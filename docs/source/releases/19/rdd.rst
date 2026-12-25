========================================
Release Description Document (Build B19)
========================================
This release of the PDS4 System is intended as an operational release of the system components to date.
The original plan for this release can be found here: `plan B19`_

The following sections can be found in this document:

.. toctree::
   :glob:
   :maxdepth: 3

   rdd.rst


PDS4 Standards and Information Model Changes
============================================
This section details the changes to the PDS4 Standards and Information Model approved by the PDS4 Change Control Board
and implemented by the PDS within the latest build period.

+--------------------------------+------------------------------------------------------------------------------------------------+
| Ref                            | Title                                                                                          |
+================================+================================================================================================+
| `pds4-information-model#1037`_ | CCB-63: International characters / Unicode support for names - IM Update                       |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1076`_ | CCB-90: Add archival_to_native back pointer to reference_type                                  |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1080`_ | CCB-100: Modify Type_List_Area to allow one or more Type_List(s)                               |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1086`_ | [documentation] CCB-63: International characters / Unicode support for names - DPH Update      |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1088`_ | CCB-92: Multi-Host Instruments                                                                 |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1092`_ | CCB-89: Incomplete set of Internal_Reference/reference_type in Product_Document                |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1094`_ | CCB-97: Product type not specified for Product Context                                         |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1096`_ | CCB-94: Add Modification_History to Ingest_LDD                                                 |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1101`_ | [documentation] CCB-90: Add archival_to_native back pointer to reference_type #1076            |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1102`_ | [documentation] CCB-92: Multi-Host Instruments #1088                                           |
+--------------------------------+------------------------------------------------------------------------------------------------+
| `pds4-information-model#1104`_ | CCB-65: Modify description attribute to be required in Telescope and Facility Context Products |
+--------------------------------+------------------------------------------------------------------------------------------------+

Software Changes
================
For each software repository, the changes are listed in 2 categories:

- Planned Updates
- Other Updates

The 'Planned Updates' are organized by 'Themes' (or 'Release Themes'), which are defined in advance and approved by the
PDS Software Working Group (see `Plan B19`_).

The 'Other Updates' occurs during the build cycle without being planned or attached to a theme. They are organized by
types (bug, enhancements, requirements, tasks). Any updates that require a de-scope of planned tasks are reviewed by the
PDS Software Working Group.

The deliveries are validated by the development team and go through an additional Integration & Test process, as
applicable, as indicated by the ```Testing Status``` column in the tables below. There are 3 possible statuses for
testing:

- |:blue_circle:| Skip Testing - Testing is not needed for this ticket. These are determined at the discretion of the
  team based upon the technical or operational nature of the closed task.
- |:yellow_circle:| Testing Needed
- |:green_circle:| Testing Complete - Initial testing complete, and test cases/results documented.

--------

Component: Cloud Node Support
-----------------------------
*PDS cloud node engineering support, tenant onboarding, and migration*

--------

Component: Cloud Operations
---------------------------
*Cloud operations, utilities, and authentication*

--------

Cloud-ops
~~~~~~~~~
*Planetary Data Cloud (PDC) Cloud Operations*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/cloud-ops#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/cloud-ops>`_
     - `Issue Tracking <https://github.com/NASA-PDS/cloud-ops/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/cloud-ops/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/cloud-ops/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/cloud-ops/releases>`_ 


Planned Updates
+++++++++++++++
`cloud-ops#34`_ Complete Migration of ATM Backup
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------+-----------------+---------------------------+
| Issue                                            | I&T Status      | Priority / Bug Severity   |
+==================================================+=================+===========================+
| `cloud-ops#34`_ Complete Migration of ATM Backup | |:blue_circle:| | unknown                   |
+--------------------------------------------------+-----------------+---------------------------+


`cloud-ops#70`_ Cloud cost monitoring and automated budget response
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`cloud-ops#71`_ Capacity guardrails and emergency stop for abusive traffic
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

--------

Outlaw-tracker
~~~~~~~~~~~~~~
*Tracking known outlaws and suspicious activity across the codebase.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/outlaw-tracker#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/outlaw-tracker>`_
     - `Issue Tracking <https://github.com/NASA-PDS/outlaw-tracker/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/outlaw-tracker/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/outlaw-tracker/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/outlaw-tracker/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                               | I&T Status        | Priority / Bug Severity   |
+=====================================================================================================================================================================+===================+===========================+
| `outlaw-tracker#78`_ [Science Cloud] Critical KEV vulnerabilities on 7 EC2 instances (test due 2026-10-29, prod due 2026-11-05)                                     | |:yellow_circle:| | s.critical                |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#86`_ [NASA-PDS/portal-drupal] CVE-2026-132165: Drupal core unauthenticated RCE via install.php — actively exploited, CISA KEV due Nov 27 (CRITICAL) | |:yellow_circle:| | s.critical                |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#74`_ [NASA-PDS/registry-api] Fix docker image vulnerability found by AWS security hub                                                               | |:yellow_circle:| | s.critical                |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#81`_ [NASA-PDS/portal-drupal/] High Composer Vulnerabilities                                                                                        | |:yellow_circle:| | unknown                   |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#77`_ [NASA-PDS/nucleus] Critical KEV vulnerabilities in ECR image pds-nucleus-tools-java (test, due 2026-10-30)                                     | |:yellow_circle:| | s.critical                |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#73`_ [NASA-PDS/portal-drupal] PHP remote code execution vulnerabilities (CVE-2026-109618, CVE-2026-109619)                                          | |:yellow_circle:| | s.critical                |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#76`_ [NASA-PDS/registry-sweepers] Critical KEV vulnerabilities in ECR image pds-registry-sweepers (prod, due 2026-11-05)                            | |:yellow_circle:| | s.critical                |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#89`_ Restrict registry API load balancer ingress to CloudFront and approved ranges                                                                  | |:blue_circle:|   | s.high                    |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: Cloud Platform Engineering
-------------------------------------
*Planetary Data Cloud platform infrastructure and engineering*

--------

Pdc-cds-infra
~~~~~~~~~~~~~
*[private] Planetary Data Cloud (PDC) Core Data Services (CDS) Infrastructure-as-Code and other infrastructure-related resources.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/pdc-cds-infra#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/pdc-cds-infra>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pdc-cds-infra/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pdc-cds-infra/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pdc-cds-infra/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pdc-cds-infra/releases>`_ 


Planned Updates
+++++++++++++++
`pdc-cds-infra#129`_ Deploy Re-usable Email Service for PROD Services (SMTP SES)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pdc-cds-infra#141`_ Develop and maintain reusable Terraform modules for Compute (EC2)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                  | I&T Status      | Priority / Bug Severity   |
+========================================================================================+=================+===========================+
| `pdc-cds-infra#141`_ Develop and maintain reusable Terraform modules for Compute (EC2) | |:blue_circle:| | unknown                   |
+----------------------------------------------------------------------------------------+-----------------+---------------------------+


`pdc-cds-infra#154`_ PDS Model Access Gateway Infrastructure as Code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                | I&T Status      | Priority / Bug Severity   |
+======================================================================+=================+===========================+
| `pdc-cds-infra#154`_ PDS Model Access Gateway Infrastructure as Code | |:blue_circle:| | unknown                   |
+----------------------------------------------------------------------+-----------------+---------------------------+


`pdc-cds-infra#193`_ WAF bot and rate protection for PDS web, API, and download traffic
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pdc-cds-infra#202`_ Notification Service: core event bus and tenant registry
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pdc-cds-infra#203`_ Notification Service: Slack and email delivery
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pdc-cds-infra#204`_ Notification Service: o11y alerting from OpenSearch UI
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pdc-cds-infra#216`_ API and load balancer throttling and origin lockdown
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pdc-cds-infra#223`_ Notification Service: S3 data integrity alerts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                 | I&T Status        | Priority / Bug Severity   |
+=======================================================================================================================================+===================+===========================+
| `pdc-cds-infra#48`_ As a data engineer, I want CloudFront real-time logs integrated with OpenSearch with egress monitoring dashboards | |:green_circle:|  | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pdc-cds-infra#166`_ As a platform engineer, I want a Route 53 private hosted zone for internal service hostnames                     | |:yellow_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pdc-cds-infra#44`_ As a data engineer, I want CloudFront real-time logs enabled for pds-main distribution                            | |:green_circle:|  | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pdc-cds-infra#121`_ As an operator, I want to manage an IP/subnet blocklist to block suspected bots without WAF access               | |:blue_circle:|   | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Pdc-tenant-infra
~~~~~~~~~~~~~~~~
*[private] Planetary Data Cloud (PDC) Tenant Infrastructure-as-Code and other infrastructure-related resources.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/pdc-tenant-infra#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/pdc-tenant-infra>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pdc-tenant-infra/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pdc-tenant-infra/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pdc-tenant-infra/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pdc-tenant-infra/releases>`_ 


Planned Updates
+++++++++++++++
`pdc-tenant-infra#27`_ Tenant S3 Bucket Baseline: archive, staged, support, ops, logs, admin
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| Issue                                                                                                                                                                            | I&T Status      | Level       | Priority / Bug Severity   |
+==================================================================================================================================================================================+=================+=============+===========================+
| `pdc-tenant-infra#45`_ As a cloud platform engineer, I want versioning enabled on all tenant buckets with bounded old-version retention                                          | |:blue_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `pdc-tenant-infra#46`_ As a cloud platform engineer, I want S3 Object Lock (Governance, 90 days) on the tenant archive bucket                                                    | |:blue_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `pdc-tenant-infra#47`_ As a cloud platform engineer, I want a dedicated logs bucket in each tenant account that receives AWS resource logs and expires access logs after 90 days | |:blue_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `pdc-tenant-infra#48`_ As a cloud platform engineer, I want every tenant bucket created with encryption, Block Public Access and TLS-only access                                 | |:blue_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `pdc-tenant-infra#50`_ As a cloud platform engineer, I want every tenant bucket tagged consistently and created in a standard region                                             | |:blue_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `pdc-tenant-infra#51`_ As a cloud platform engineer, I want a Terraform remote-state bucket bootstrapped in each tenant account before the baseline buckets                      | |:blue_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+


`pdc-tenant-infra#54`_ Separate reusable tenant infrastructure from per-tenant deployment config
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pdc-tenant-infra#80`_ Tenant Bucket Access: Nucleus, CloudFront, and Node Access Grants
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                                                                        | I&T Status      | Priority / Bug Severity   |
+==============================================================================================================================================================+=================+===========================+
| `pdc-tenant-infra#30`_ As a cloud platform engineer, I want an S3 Intelligent-Tiering lifecycle policy on all non-backup, non-logs tenant buckets            | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `pdc-tenant-infra#72`_ As a node operator, I want an S3 Inventory report of the tenant archive bucket delivered to the logs bucket and kept for 24 months    | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `pdc-tenant-infra#32`_ As a cloud platform engineer, I want a lifecycle rule on all tenant buckets to abort incomplete multipart uploads                     | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `pdc-tenant-infra#29`_ As a cloud platform engineer, I want S3 server access logging enabled on the tenant archive bucket with partition-friendly key format | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Pdc-tf-modules
~~~~~~~~~~~~~~
*PRIVATE REPO. PDS Terraform Modules.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/pdc-tf-modules#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/pdc-tf-modules>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pdc-tf-modules/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pdc-tf-modules/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pdc-tf-modules/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pdc-tf-modules/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                       | I&T Status        | Priority / Bug Severity   |
+=============================================================================================================================================+===================+===========================+
| `pdc-tf-modules#51`_ As a developer/operator, I want a reusable bastion host module so that I can securely access private EC2s within a VPC | |:yellow_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pdc-tf-modules#53`_ As a platform engineer whose dev account was destroyed, I want to have termination protection enabled for EC2s         | |:yellow_circle:| | p.should-have             |
+---------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                               | I&T Status      | Priority / Bug Severity   |
+=====================================================================================+=================+===========================+
| `pdc-tf-modules#60`_ Redesign EC2 module without launch template for new components | |:blue_circle:| | p.should-have             |
+-------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Component: Cybersecurity
------------------------
*PDS cybersecurity authorization, compliance, and ATO planning*

--------

Component: Data Upload Manager
------------------------------
*Data Upload Manager (DUM) for managing data uploads to PDC*

--------

Data-upload-manager
~~~~~~~~~~~~~~~~~~~
*Data Upload Manager (DUM) component for managing the interface for data uploads to the Planetary Data Cloud from Data Providers and PDS Nodes.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/data-upload-manager>`_
     - `Github Repo <https://github.com/NASA-PDS/data-upload-manager>`_
     - `Issue Tracking <https://github.com/NASA-PDS/data-upload-manager/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/data-upload-manager/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/data-upload-manager/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/data-upload-manager/releases>`_ 


Planned Updates
+++++++++++++++
`data-upload-manager#391`_ Onboard remaining nodes to upload web logs via DUM
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                 | I&T Status        | Priority / Bug Severity   |
+=======================================================================================================================================+===================+===========================+
| `data-upload-manager#390`_ DUM does not run correctly on Windows OS due to multiple compatibility issues                              | |:blue_circle:|   | s.high                    |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `data-upload-manager#384`_ Authorizer does not support multiple Cognito user groups per node ID                                       | |:yellow_circle:| | s.high                    |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `data-upload-manager#387`_ DUM does not upload weblogs on Windows OS                                                                  | |:green_circle:|  | s.high                    |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `data-upload-manager#410`_ DUM bucket map YAML lacks effective configuration management, causing weblog uploads to fail with HTTP 500 | |:yellow_circle:| | s.critical                |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `data-upload-manager#392`_ Dry run actually ran when placed at the end of the command list                                            | |:green_circle:|  | s.high                    |
+---------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                                   | I&T Status        | Priority / Bug Severity   |
+=========================================================================================================================================================================+===================+===========================+
| `data-upload-manager#399`_ As a PDS engineer, I want a REGIONAL DUM API Gateway to require a WAF web ACL, so that no API is deployed publicly without restricted access | |:yellow_circle:| | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `data-upload-manager#412`_ As a PDS Operator, I want to smoke test weblog ingress after a DUM deployment                                                                | |:yellow_circle:| | unknown                   |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: Deep Archive
-----------------------
*PDS Open Archival Information System (OAIS) utilities for deep archive operations*

--------

Deep-archive
~~~~~~~~~~~~
*PDS Open Archival Information System (OAIS) utilities, including Submission Information Package (SIP) and Archive Information Package (AIP) generators*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/deep-archive/>`_
     - `Github Repo <https://github.com/NASA-PDS/deep-archive>`_
     - `Issue Tracking <https://github.com/NASA-PDS/deep-archive/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/deep-archive/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/deep-archive/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/deep-archive/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                                         | I&T Status        | Priority / Bug Severity   |
+===============================================================================================================================================================================+===================+===========================+
| `deep-archive#258`_ pds-deep-registry-archive generates incomplete AIP/SIP for bundles that reference collections by LID only (no ref_lidvid_collection; finds 0 collections) | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `deep-archive#260`_ pds-deep-registry-archive does not report invalid file references and checksums in the registry                                                           | |:yellow_circle:| | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: Devops
-----------------
*DevOps tools, CI/CD pipelines, and automation infrastructure*

--------

Ldd-gen-action
~~~~~~~~~~~~~~
*Do a "roundup" of a local data dictionary, a/k/a PDS-style continuous integration for local data dictionary*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/ldd-gen-action#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/ldd-gen-action>`_
     - `Issue Tracking <https://github.com/NASA-PDS/ldd-gen-action/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/ldd-gen-action/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/ldd-gen-action/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/ldd-gen-action/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                    | I&T Status        | Priority / Bug Severity   |
+==========================================================================================================+===================+===========================+
| `ldd-gen-action#10`_ validate 5.0.0 fails with UnsupportedClassVersionError due to Java version mismatch | |:yellow_circle:| | s.critical                |
+----------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Pdsen-maven-parent
~~~~~~~~~~~~~~~~~~
*PDS Engineering Node Maven Parent POM*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/pdsen-maven-parent#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/pdsen-maven-parent>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pdsen-maven-parent/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pdsen-maven-parent/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pdsen-maven-parent/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pdsen-maven-parent/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+--------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                      | I&T Status        | Priority / Bug Severity   |
+============================================================================================+===================+===========================+
| `pdsen-maven-parent#69`_ 401 error in stable builds requires manual build/push to sonatype | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Roundup-action
~~~~~~~~~~~~~~
*Do a "roundup", a/k/a PDS-style continuous integration and delivery*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/roundup-action#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/roundup-action>`_
     - `Issue Tracking <https://github.com/NASA-PDS/roundup-action/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/roundup-action/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/roundup-action/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/roundup-action/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+--------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                  | I&T Status        | Priority / Bug Severity   |
+========================================================================================================+===================+===========================+
| `roundup-action#194`_ Stable roundup requirements step generates requirements for the previous release | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                             | I&T Status        | Priority / Bug Severity   |
+===================================================================================================+===================+===========================+
| `roundup-action#182`_ Add Alpine edge community repo to support openjdk25 and other edge packages | |:yellow_circle:| | p.should-have             |
+---------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: DOI Service
----------------------
*Digital Object Identifier (DOI) service for PDS data products*

--------

Component: Integration And Testing
----------------------------------
*Integration and testing infrastructure*

--------

Component: Nucleus
------------------
*Nucleus workflow platform for planetary data processing*

--------

Nucleus
~~~~~~~
*Nucleus is a software platform used to create workflows for the Planetary Data (PDS).*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/nucleus>`_
     - `Github Repo <https://github.com/NASA-PDS/nucleus>`_
     - `Issue Tracking <https://github.com/NASA-PDS/nucleus/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/nucleus/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/nucleus/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/nucleus/releases>`_ 


Planned Updates
+++++++++++++++
`nucleus#178`_ Design and Implement PDS Common Logging Libraries for Java and Python
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#207`_ Develop naming guideline for Airflow DAGs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#225`_ Develop and implement a consistent DAG naming scheme across PDS Nucleus and related repositories
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#231`_ Optimize Nucleus Workflows Based on LROC Processing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                    | I&T Status      | Priority / Bug Severity   |
+==========================================================================================================+=================+===========================+
| `nucleus#222`_ Nucleus Dev Test Env - Harvest ECS task fails with 404 fetching AWS container credentials | |:blue_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Component: Observability
------------------------
*PDC Observability, web analytics tools and monitoring*

--------

O11y-cloudfront-batch
~~~~~~~~~~~~~~~~~~~~~
*None*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/web-analytics>`_
     - `Github Repo <https://github.com/NASA-PDS/o11y-cloudfront-batch>`_
     - `Issue Tracking <https://github.com/NASA-PDS/o11y-cloudfront-batch/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/o11y-cloudfront-batch/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/o11y-cloudfront-batch/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/o11y-cloudfront-batch/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                          | I&T Status        | Priority / Bug Severity   |
+================================================================================================================+===================+===========================+
| `o11y-cloudfront-batch#146`_ OpenSearch production domain is out of disk and blocks indexing of web logs       | |:yellow_circle:| | s.critical                |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `o11y-cloudfront-batch#107`_ Logstash falls behind on log processing due to insufficient JVM heap              | |:blue_circle:|   | unknown                   |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `o11y-cloudfront-batch#121`_ Logstash EC2 Route53 record is not in a private hosted zone and should be removed | |:yellow_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                               | I&T Status        | Priority / Bug Severity   |
+=====================================================================================================================+===================+===========================+
| `o11y-cloudfront-batch#53`_ As a user, I want to automatically deploy all cloudfront batch observability components | |:blue_circle:|   | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `o11y-cloudfront-batch#112`_ As a Node Operator, I want to deploy with only specific PDS node pipelines enabled     | |:yellow_circle:| | p.should-have             |
+---------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

O11y-platform
~~~~~~~~~~~~~
*Shared OpenSearch-backed Observability platform for the Planetary Data Cloud integrating web-analytics and real-time egress monitoring into an integrated system.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/o11y-platform#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/o11y-platform>`_
     - `Issue Tracking <https://github.com/NASA-PDS/o11y-platform/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/o11y-platform/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/o11y-platform/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/o11y-platform/releases>`_ 


Planned Updates
+++++++++++++++
`o11y-platform#40`_ Implement and deploy observability (o11y) platform stack
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                        | I&T Status      | Priority / Bug Severity   |
+==============================================================================+=================+===========================+
| `o11y-platform#40`_ Implement and deploy observability (o11y) platform stack | |:blue_circle:| | unknown                   |
+------------------------------------------------------------------------------+-----------------+---------------------------+


`o11y-platform#43`_ Private DNS for observability platform internal hostnames
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                         | I&T Status      | Priority / Bug Severity   |
+===============================================================================+=================+===========================+
| `o11y-platform#43`_ Private DNS for observability platform internal hostnames | |:blue_circle:| | unknown                   |
+-------------------------------------------------------------------------------+-----------------+---------------------------+


--------

Component: Operations
---------------------
*PDS Engineering Node operations and issue tracking*

--------

Component: PDS4 Information Model
---------------------------------
*PDS4 Information Model, ontology, and data dictionary tools*

--------

Pds4-context-products
~~~~~~~~~~~~~~~~~~~~~
*Repository for managing PDS4 Context Products*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/pds4-context-products#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/pds4-context-products>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pds4-context-products/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pds4-context-products/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pds4-context-products/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pds4-context-products/releases>`_ 


Planned Updates
+++++++++++++++
`pds4-context-products#101`_ Consolidate Reserved Context and Bundle LIDs into GitHub
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                              | I&T Status      | Priority / Bug Severity   |
+====================================================================================+=================+===========================+
| `pds4-context-products#130`_ Many context products do not belong to any collection | |:blue_circle:| | s.low                     |
+------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Pds4-information-model
~~~~~~~~~~~~~~~~~~~~~~
*The software tools and data necessary for generating the Information Model including PDS4 ontology, data, and information model.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/pds4-information-model/>`_
     - `Github Repo <https://github.com/NASA-PDS/pds4-information-model>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pds4-information-model/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pds4-information-model/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pds4-information-model/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pds4-information-model/releases>`_ 


Planned Updates
+++++++++++++++
`pds4-information-model#1017`_ B18 Standards Documents Updates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                                                                                    | I&T Status        | Level       | Priority / Bug Severity   |
+==========================================================================================================================+===================+=============+===========================+
| `pds4-information-model#1102`_ [documentation] CCB-92: Multi-Host Instruments #1088                                      | |:yellow_circle:| | requirement | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `pds4-information-model#1101`_ [documentation] CCB-90: Add archival_to_native back pointer to reference_type #1076       | |:yellow_circle:| | requirement | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `pds4-information-model#1086`_ [documentation] CCB-63: International characters / Unicode support for names - DPH Update | |:yellow_circle:| | requirement | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+


`pds4-information-model#1026`_ Complete v1.0 of OPS LDD
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------+-----------------+---------------------------+
| Issue                                                   | I&T Status      | Priority / Bug Severity   |
+=========================================================+=================+===========================+
| `pds4-information-model#1026`_ Complete v1.0 of OPS LDD | |:blue_circle:| | unknown                   |
+---------------------------------------------------------+-----------------+---------------------------+


`pds4-information-model#1112`_ B19 Information Model SCR Implementation and LDDTool Updates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pds4-information-model#1113`_ B19 SCR Freeze
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pds4-information-model#1114`_ B19 Information Model Delivery to I&T
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pds4-information-model#1115`_ B19 Standards Documents Updates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pds4-information-model#1117`_ Generate the PDS4 Data Dictionary documentation site with LDDTool without Oxygen
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                   | I&T Status        | Priority / Bug Severity   |
+=========================================================================================================+===================+===========================+
| `pds4-information-model#1094`_ CCB-97: Product type not specified for Product Context                   | |:green_circle:|  | p.must-have               |
+---------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pds4-information-model#1076`_ CCB-90: Add archival_to_native back pointer to reference_type            | |:green_circle:|  | p.must-have               |
+---------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pds4-information-model#1037`_ CCB-63: International characters / Unicode support for names - IM Update | |:green_circle:|  | p.must-have               |
+---------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pds4-information-model#1096`_ CCB-94: Add Modification_History to Ingest_LDD                           | |:yellow_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+--------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                          | I&T Status      | Priority / Bug Severity   |
+================================================================================+=================+===========================+
| `pds4-information-model#1079`_ [namespace-registry] add new namespace di       | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1098`_ [namespace-registry] add new namespace ro_miro  | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1109`_ [namespace-registry] add new namespace samp     | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1097`_ [namespace-registry] add new namespace ro_alice | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Component: PDS4 Viewer
----------------------
*Tools for viewing and visualizing PDS4 data products*

--------

Pds4-jparser
~~~~~~~~~~~~
*Java Library providing APIs for parsing and exporting information on PDS4 products, including table and image objects to various formats including CSV, PNG, VICAR, FITs, etc.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/pds4-jparser/>`_
     - `Github Repo <https://github.com/NASA-PDS/pds4-jparser>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pds4-jparser/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pds4-jparser/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pds4-jparser/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pds4-jparser/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                      | I&T Status        | Priority / Bug Severity   |
+============================================================================================================================+===================+===========================+
| `pds4-jparser#230`_ Memory mappings retained after ByteWiseFileAccessor.close() prevent temporary directory cleanup on NFS | |:yellow_circle:| | s.low                     |
+----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pds4-jparser#52`_ Fix code scanning alert - Resolving XML external entity in user-controlled data                         | |:yellow_circle:| | s.low                     |
+----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                   | I&T Status        | Priority / Bug Severity   |
+=========================================================================================================+===================+===========================+
| `pds4-jparser#98`_ Fix code scanning alert - Comparison of narrow type with wide type in loop condition | |:yellow_circle:| | p.should-have             |
+---------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pds4-jparser#15`_ Upgrade JAXB per AccessInjector WARNING from previous errors                         | |:yellow_circle:| | p.could-have              |
+---------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: Peppi
----------------
*Planetary Data Explorer Python (PEPPi) client library*

--------

Component: Registry Tools
-------------------------
*PDS Registry backend services and data loading tools*

--------

Registry
~~~~~~~~
*PDS Registry provides service and software application necessary for tracking, searching, auditing, locating, and maintaining artifacts within the system. These artifacts can range from data files and label files, schemas, dictionary definitions for objects and elements, services, etc.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/registry>`_
     - `Github Repo <https://github.com/NASA-PDS/registry>`_
     - `Issue Tracking <https://github.com/NASA-PDS/registry/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/registry/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/registry/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/registry/releases>`_ 


Planned Updates
+++++++++++++++
`registry#517`_ Integrate Registry sub-components with New Managed Opensearch
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry#607`_ Update Registry components to support the new OPS LDD
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry#609`_ Audit registry for data issues affecting fidelity of the registry (report card and remaining work per node)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+
| Issue                                                                                                    | I&T Status        | Level   | Priority / Bug Severity   |
+==========================================================================================================+===================+=========+===========================+
| `registry#615`_ GEO: resolve version and inventory mismatches that leave 1,324 products without ancestry | |:yellow_circle:| | bug     | s.medium                  |
+----------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+


`registry#620`_ Enable continuous deployment to Dev venue for registry components
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                        | I&T Status        | Priority / Bug Severity   |
+==============================================================================================================+===================+===========================+
| `registry#630`_ Clean up urn:nasa:pds:mars2020_mission bundle versions from the registry                     | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry#582`_ Members missing in collections seen from API for `urn:nasa:pds:lp-er-calibrated` collections | |:yellow_circle:| | s.high                    |
+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry#608`_ ATM registry index mapping lacks alternate_ids and _package_id                               | |:yellow_circle:| | s.critical                |
+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Registry-api
~~~~~~~~~~~~
*Web API service for the PDS Registry, providing the implementation of the PDS Search API (https://github.com/nasa-pds/pds-api) for the PDS Registry.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/pds-api>`_
     - `Github Repo <https://github.com/NASA-PDS/registry-api>`_
     - `Issue Tracking <https://github.com/NASA-PDS/registry-api/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/registry-api/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/registry-api/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/registry-api/releases>`_ 


Planned Updates
+++++++++++++++
`registry-api#768`_ Complete Transition to Full Structured XML Metadata in Registry
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+-----------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                   | I&T Status        | Priority / Bug Severity   |
+=========================================================================================================================================+===================+===========================+
| `registry-api#832`_ Registry API productList fetches blob fields into heap causing OOM crash loop in ECS                                | |:yellow_circle:| | s.critical                |
+-----------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-api#830`_ Received 503 errors from the API in production                                                                      | |:yellow_circle:| | s.high                    |
+-----------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-api#829`_ Collection /members endpoint does not return complete member count for `mars2020_navcam_ops_stereo:data` collection | |:green_circle:|  | s.high                    |
+-----------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-api#788`_ Products endpoint returns multiple versions of the same LID in a single query                                       | |:green_circle:|  | s.high                    |
+-----------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-api#860`_ Registry API returns 500 error on any request since 11/27/2026                                                      | |:yellow_circle:| | s.critical                |
+-----------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                         | I&T Status      | Priority / Bug Severity   |
+===============================================================================================================+=================+===========================+
| `registry-api#759`_ As a developer, I want to run the integration tests locally and have github actions do it | |:blue_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Registry-legacy-solr
~~~~~~~~~~~~~~~~~~~~
*Legacy Registry Software components leveraging Apache Solr. Includes Legacy Harvest Tool, Registry Manager, PDS3 Catalog Tool, and Search Core library. These components provide the capabilities for loading PDS3 and PDS4 data into the Legacy Solr Registry, driving the PDS keyword search.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/registry-legacy-solr#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/registry-legacy-solr>`_
     - `Issue Tracking <https://github.com/NASA-PDS/registry-legacy-solr/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/registry-legacy-solr/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/registry-legacy-solr/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/registry-legacy-solr/releases>`_ 


Planned Updates
+++++++++++++++
`registry-legacy-solr#301`_ Improve keyword search results with context product metadata and safer operations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                                                                                                                                            | I&T Status        | Level       | Priority / Bug Severity   |
+==================================================================================================================================================================================+===================+=============+===========================+
| `registry-legacy-solr#293`_ Keyword search handler does not search the text field, giving different results than archive-filter                                                  | |:yellow_circle:| | bug         | s.medium                  |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `registry-legacy-solr#261`_ archive-filter collapse returns older version when text query only matches older version of same LID                                                 | |:yellow_circle:| | bug         | s.medium                  |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `registry-legacy-solr#296`_ As a node operator, I want to upgrade and restore the Legacy Solr Registry without reloading all data                                                | |:yellow_circle:| | requirement | p.should-have             |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `registry-legacy-solr#299`_ As a user, I want harvest to take names, types and aliases from registered context products, so that keyword search finds products by any known name | |:yellow_circle:| | requirement | p.should-have             |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `registry-legacy-solr#300`_ As a user, I want keyword search to match and boost context-product aliases                                                                          | |:yellow_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `registry-legacy-solr#307`_ As a user, I want keyword search to recognize LIDs and LIDVIDs, so that I can find a bundle, collection or document from its identifier              | |:yellow_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+---------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                     | I&T Status        | Priority / Bug Severity   |
+===========================================================================================================================+===================+===========================+
| `registry-legacy-solr#286`_ ESA PSA sync missing collections for urn:esa:psa:em16_tgo_cas (and possibly others)           | |:blue_circle:|   | s.medium                  |
+---------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-legacy-solr#292`_ (Bad) PSA XML labels are not processable by Harvest due to missing `inventory reference_type` | |:yellow_circle:| | s.medium                  |
+---------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                       | I&T Status        | Priority / Bug Severity   |
+=============================================================================================================================================================+===================+===========================+
| `registry-legacy-solr#317`_ As a data user, I want to search by Science_Facets values so that I can find products by what the data is about                 | |:yellow_circle:| | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-legacy-solr#315`_ As a registry operator, I want to install a release and upgrade the registry with one script                                    | |:yellow_circle:| | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-legacy-solr#318`_ As a data user, I want keyword search to understand synonyms for science facets so that I can find products with my own wording | |:yellow_circle:| | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Registry-loader
~~~~~~~~~~~~~~~
*Tools used to load and update data in the registry, currently harvest and registry manager package in a docker image. *

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/registry-loader#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/registry-loader>`_
     - `Issue Tracking <https://github.com/NASA-PDS/registry-loader/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/registry-loader/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/registry-loader/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/registry-loader/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                              | I&T Status        | Priority / Bug Severity   |
+====================================================================================================================================+===================+===========================+
| `registry-loader#147`_ Harvest summary log per-product-type counts do not match actual success counts                              | |:blue_circle:|   | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#169`_ Changing archive status with a package ID reports "could not be updated" after a successful update          | |:yellow_circle:| | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#179`_ Harvest does not normalize some PDS4 date fields, causing OpenSearch date parse failures (e.g. 2012-05-21Z) | |:yellow_circle:| | s.high                    |
+------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#160`_ PDS4_PDS_1K00 is not found                                                                                  | |:blue_circle:|   | s.low                     |
+------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#188`_ Harvest does not obtain credentials: credentials endpoint returns HTTP 500 at startup                       | |:yellow_circle:| | s.critical                |
+------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                  | I&T Status      | Priority / Bug Severity   |
+========================================================================================================+=================+===========================+
| `registry-loader#157`_ As a registry user/operator, I want harvest to be robust to incomplete LDD load | |:blue_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Registry-sweepers
~~~~~~~~~~~~~~~~~
*Scripts that run regularly on the registry database, to clean and consolidate information *

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/registry-sweepers#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/registry-sweepers>`_
     - `Issue Tracking <https://github.com/NASA-PDS/registry-sweepers/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/registry-sweepers/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/registry-sweepers/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/registry-sweepers/releases>`_ 


Planned Updates
+++++++++++++++
`registry-sweepers#289`_ Develop Testing Framework for Sweepers
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry-sweepers#312`_ Sweepers updates to improve registry integrity of product membership and ancestry
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                                                      | I&T Status        | Priority / Bug Severity   |
+============================================================================================================================================================================================+===================+===========================+
| `registry-sweepers#284`_ ancestry sweeper does not link a bundle to a re-harvested collection when the bundle is already stamped, leaving collection ancestor_refs empty and /members at 0 | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: Search API
---------------------
*PDS Search API and client libraries*

--------

Component: System Engineering
-----------------------------
*System-level engineering, requirements, and documentation*

--------

.github
~~~~~~~
*GitHub-specific defaults for the Engineering Node of the Planetary Data System*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/.github#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/.github>`_
     - `Issue Tracking <https://github.com/NASA-PDS/.github/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/.github/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/.github/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/.github/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                                | I&T Status      | Priority / Bug Severity   |
+======================================================================================================================+=================+===========================+
| `.github#23`_ As a PDS Engineering Manager, I want a script to move open sprint-backlog issues to a new build sprint | |:blue_circle:| | p.should-have             |
+----------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Lasso-issues
~~~~~~~~~~~~
*Utilities for wrapping GitHub API for creating specific data structures and reports from GitHub issues*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/lasso-issues#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/lasso-issues>`_
     - `Issue Tracking <https://github.com/NASA-PDS/lasso-issues/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/lasso-issues/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/lasso-issues/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/lasso-issues/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                        | I&T Status        | Priority / Bug Severity   |
+==============================================================================================+===================+===========================+
| `lasso-issues#75`_ TestRail script does not look at private repositories                     | |:yellow_circle:| | s.critical                |
+----------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `lasso-issues#71`_ Some TestRail cases are not translating the Acceptance Criteria correctly | |:blue_circle:|   | p.must-have               |
+----------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Lasso-requirements
~~~~~~~~~~~~~~~~~~
*Requirements reports of software projects based on GitHub issues*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/lasso-requirements#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/lasso-requirements>`_
     - `Issue Tracking <https://github.com/NASA-PDS/lasso-requirements/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/lasso-requirements/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/lasso-requirements/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/lasso-requirements/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------+-------------------+---------------------------+
| Issue                                                    | I&T Status        | Priority / Bug Severity   |
+==========================================================+===================+===========================+
| `lasso-requirements#3`_ Roundup Action workflows missing | |:yellow_circle:| | s.low                     |
+----------------------------------------------------------+-------------------+---------------------------+

--------

Systems-engineering
~~~~~~~~~~~~~~~~~~~
*Issue tracking repository as a centralized entry point for general PDS software bugs and feature requests.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/systems-engineering#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/systems-engineering>`_
     - `Issue Tracking <https://github.com/NASA-PDS/systems-engineering/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/systems-engineering/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/systems-engineering/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/systems-engineering/releases>`_ 


Planned Updates
+++++++++++++++
`systems-engineering#159`_ B18 Triage Security Code Scans
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------+-----------------+---------------------------+
| Issue                                                     | I&T Status      | Priority / Bug Severity   |
+===========================================================+=================+===========================+
| `systems-engineering#159`_ B18 Triage Security Code Scans | |:blue_circle:| | unknown                   |
+-----------------------------------------------------------+-----------------+---------------------------+


`systems-engineering#165`_ Design and implement account structure mapping to developer tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                        | I&T Status      | Priority / Bug Severity   |
+==============================================================================================+=================+===========================+
| `systems-engineering#165`_ Design and implement account structure mapping to developer tasks | |:blue_circle:| | unknown                   |
+----------------------------------------------------------------------------------------------+-----------------+---------------------------+


`systems-engineering#173`_ Capability Mapping and Workforce Alignment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`systems-engineering#177`_ Replace EOL ColdFusion PDS Subscription Service
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`systems-engineering#197`_ B19 Increment A Planning
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------+-----------------+---------------------------+
| Issue                                               | I&T Status      | Priority / Bug Severity   |
+=====================================================+=================+===========================+
| `systems-engineering#197`_ B19 Increment A Planning | |:blue_circle:| | unknown                   |
+-----------------------------------------------------+-----------------+---------------------------+


`systems-engineering#198`_ B19 Increment B Pre-planning
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`systems-engineering#199`_ B19 Increment B Planning
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`systems-engineering#200`_ B19 Increment B Sustaining: Bugs, Urgent Requests and Priority Changes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`systems-engineering#201`_ B19 Triage Security Code Scans
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

--------

Component: System Tools
-----------------------
*System-level utilities and libraries*

--------

Component: Validate
-------------------
*PDS4 data product validation tools*

--------

Validate
~~~~~~~~
*Validates PDS4 product labels, data and PDS3 Volumes*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/validate/>`_
     - `Github Repo <https://github.com/NASA-PDS/validate>`_
     - `Issue Tracking <https://github.com/NASA-PDS/validate/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/validate/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/validate/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/validate/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                          | I&T Status        | Priority / Bug Severity   |
+================================================================================================================+===================+===========================+
| `validate#1696`_ Validate is issuing spurious WARNING messages for files associated with directory_path_name   | |:yellow_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1684`_ ValidationTarget cache key ignores source and type parameters, causing incorrect cache hits   | |:yellow_circle:| | s.low                     |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1632`_ Unexpected context_ref_mismatch warnings                                                      | |:yellow_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1738`_ Validate install page system requirements do not state Java 25 is required                    | |:yellow_circle:| | unknown                   |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1726`_ Non-useful error message with bad bundle.xml                                                  | |:yellow_circle:| | s.low                     |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1656`_ validate WARNs if value is below valid_minimum but equals missing_constant                    | |:yellow_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1735`_ Validate .json not being updated anymore?                                                     | |:yellow_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1691`_ validate does not exit non-zero when a fatal internal error occurs during validation          | |:yellow_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1687`_ validate does not exit non-zero when it finds no products (error.execution.no_products_found) | |:yellow_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1698`_ Validate gives errors for non PDF/A-compliant PDFs that do not claim to be PDF/A              | |:yellow_circle:| | s.high                    |
+----------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+-----------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                   | I&T Status        | Priority / Bug Severity   |
+=========================================================================================================================================+===================+===========================+
| `validate#1713`_ As a PDS data engineer/data provider, I want to reduce the number of similar warnings issued for a single data product | |:yellow_circle:| | p.could-have              |
+-----------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                       | I&T Status        | Priority / Bug Severity   |
+=============================================================================================================================+===================+===========================+
| `validate#1620`_ Refactor: AggregateManager static mutable state and ArrayList return types                                 | |:yellow_circle:| | p.should-have             |
+-----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#150`_ Update software to handle catalog files the same fashion when specified via command-line versus config file | |:yellow_circle:| | p.could-have              |
+-----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: Web Content
----------------------
*PDS website content management and legacy systems*

--------

Edwg
~~~~
*PDS Editorial Working Group Working Area*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/EdWG#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/EdWG>`_
     - `Issue Tracking <https://github.com/NASA-PDS/EdWG/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/EdWG/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/EdWG/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/EdWG/releases>`_ 


Planned Updates
+++++++++++++++
`EdWG#53`_ Phase 1: PDS Website Page Content Migration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------+-----------------+---------------------------+
| Issue                                                  | I&T Status      | Priority / Bug Severity   |
+========================================================+=================+===========================+
| `EdWG#53`_ Phase 1: PDS Website Page Content Migration | |:blue_circle:| | unknown                   |
+--------------------------------------------------------+-----------------+---------------------------+


`EdWG#140`_ Generate and Load all Tools and Services Products into Registry
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

--------

Portal
~~~~~~
*Parent repository for the NASA Planetary Data System (PDS) portal ecosystem. It serves as the central location for tracking update requests, tasks, and issues related to the pds.nasa.gov website.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://pds.nasa.gov>`_
     - `Github Repo <https://github.com/NASA-PDS/portal>`_
     - `Issue Tracking <https://github.com/NASA-PDS/portal/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/portal/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/portal/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/portal/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                          | I&T Status        | Priority / Bug Severity   |
+================================================================================================================================================+===================+===========================+
| `portal#167`_ Proactive instead of Reactive: As a Portal content editor, I want to access all Drupal editing endpoints without getting blocked | |:yellow_circle:| | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal#164`_ Homepage Planetary Bodies & Systems dropdowns are not sorted by name                                                             | |:yellow_circle:| | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal#166`_ Portal editing emits intermittent errors                                                                                         | |:yellow_circle:| | s.high                    |
+------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: Web Design
---------------------
*PDS Web Design System (WDS) components and implementations*

--------

Component: Web Dev
------------------
*Web development tools and demonstration applications*

--------

Portal-drupal
~~~~~~~~~~~~~
*The codebase which serves the PDS Portal*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/portal-drupal#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/portal-drupal>`_
     - `Issue Tracking <https://github.com/NASA-PDS/portal-drupal/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/portal-drupal/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/portal-drupal/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/portal-drupal/releases>`_ 


Planned Updates
+++++++++++++++
`portal-drupal#186`_ Re-evaluate Dependabot and security dependency alert triage process
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`portal-drupal#190`_ Improve filtering of searches with autocomplete
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                        | I&T Status        | Priority / Bug Severity   |
+==============================================================================================================+===================+===========================+
| `portal-drupal#170`_ Deployment works but shows an error message at the end                                  | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal-drupal#194`_ Contact form confirmation message does not provide informative text                     | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal-drupal#197`_ Portal Target tab is not sorted and targets named without a LID reference are not shown | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal-drupal#196`_ PDS4 document collections do not resolve to pds.mcp.nasa.gov URLs                       | |:yellow_circle:| | s.critical                |
+--------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+--------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                    | I&T Status       | Priority / Bug Severity   |
+==========================================================================+==================+===========================+
| `portal-drupal#22`_ As a PDS Manager, I want to track web portal metrics | |:green_circle:| | p.must-have               |
+--------------------------------------------------------------------------+------------------+---------------------------+

--------

Portal-infra
~~~~~~~~~~~~
*Infrastructure for the CMS for the PDS home page ("portal")*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://pds-sit.mcp.nasa.gov/>`_
     - `Github Repo <https://github.com/NASA-PDS/portal-infra>`_
     - `Issue Tracking <https://github.com/NASA-PDS/portal-infra/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/portal-infra/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/portal-infra/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/portal-infra/releases>`_ 


Planned Updates
+++++++++++++++
`portal-infra#189`_ Re-evaluate deployment architecture to remove core dependency on the community Drupal Docker image
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                                  | I&T Status      | Priority / Bug Severity   |
+========================================================================================================================+=================+===========================+
| `portal-infra#189`_ Re-evaluate deployment architecture to remove core dependency on the community Drupal Docker image | |:blue_circle:| | unknown                   |
+------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+---------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                       | I&T Status        | Priority / Bug Severity   |
+=============================================================================================+===================+===========================+
| `portal-infra#180`_ Media uploads result in error message                                   | |:yellow_circle:| | s.high                    |
+---------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal-infra#192`_ Deployment failed with permissions issue in user_data                   | |:blue_circle:|   | unknown                   |
+---------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal-infra#176`_ Portal Drupal—and other services—do not survive overnight or EC2 reboot | |:blue_circle:|   | unknown                   |
+---------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Portal-search
~~~~~~~~~~~~~
*A simplified search interface for NASA's CMR Data Catalog*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://www.earthdata.nasa.gov/data/catalog>`_
     - `Github Repo <https://github.com/NASA-PDS/portal-search>`_
     - `Issue Tracking <https://github.com/NASA-PDS/portal-search/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/portal-search/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/portal-search/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/portal-search/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+-------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                         | I&T Status        | Priority / Bug Severity   |
+===============================================================================================================================+===================+===========================+
| `portal-search#30`_ Portal keyword search returns different results depending on word order when a trailing wildcard is added | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal-search#31`_ Portal search facets do not update when a facet value is selected                                         | |:yellow_circle:| | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Other Coverage
--------------
*Repositories not assigned to a specific component.*

Release Summary Metrics
=======================
This section provides a summary of the issues addressed in this release, organized by issue type.


+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| Component/Repo                 | Bugs   | Enhancements   | Requirements   | Tasks   | Themes   | Total   |
+================================+========+================+================+=========+==========+=========+
| **Cloud Operations**           | 8      | 0              | 0              | 0       | 3        | 11      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Cloud Platform Engineering** | 0      | 1              | 16             | 0       | 12       | 29      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Data Upload Manager**        | 5      | 0              | 2              | 0       | 1        | 8       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Deep Archive**               | 2      | 0              | 0              | 0       | 0        | 2       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Devops**                     | 3      | 0              | 1              | 0       | 0        | 4       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Nucleus**                    | 1      | 0              | 0              | 0       | 4        | 5       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Observability**              | 3      | 0              | 2              | 0       | 2        | 7       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **PDS4 Information Model**     | 1      | 4              | 7              | 0       | 8        | 20      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **PDS4 Viewer**                | 2      | 2              | 0              | 0       | 0        | 4       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Registry Tools**             | 19     | 0              | 9              | 0       | 8        | 36      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **System Engineering**         | 3      | 0              | 1              | 0       | 9        | 13      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Validate**                   | 10     | 2              | 1              | 0       | 0        | 13      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Web Content**                | 3      | 0              | 0              | 0       | 2        | 5       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Web Dev**                    | 9      | 0              | 1              | 0       | 3        | 13      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **TOTAL**                      | **69** | **9**          | **40**         | **0**   | **52**   | **170** |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+


Liens
=====

+---------+---------+-------------+
| Issue   | Title   | Rationale   |
+=========+=========+=============+
+---------+---------+-------------+

Engineering Node Software Catalog
=================================
The Engineering Node Software resources are listed in the `Software Release Summary (B19)`_

Installation and Operation
==========================
PDS Engineering Node Software have 3 different venues/purposes for execution: Standalone, Discipline Node Deployment or
Engineering Node-only Deployment
For the Installation and Operation manual see the `users manuals` in the software summary sections below:

- `PDS Standalone`_

- `PDS Discipline Nodes`_

- `PDS Engineering Node Only`_

Reference documents
===================
This section details the controlling and applicable documents referenced for this release. The controlling documents are
as follows:

- PDS Level 1, 2 and 3 Requirements, April 20, 2017.

- PDS4 Project Plan, July 17, 2013.

- PDS4 System Architecture Specification, Version 1.3, September 1, 2013.

- PDS4 Operations Concept, Version 1.0, September 1, 2013.

- PDS Harvest Tool Software Requirements and Design Document (SRD/SDD), Version 1.2, September 1, 2013.

- PDS Preparation Tools Software Requirements and Design Document (SRD/SDD), Version 0.3, September 1, 2013.

- PDS Registry Service Software Requirements and Design Document (SRD/SDD), Version 1.1, September 1, 2013.

- PDS Report Service Software Requirements and Design Document (SRD/SDD), Version 1.1, September 1, 2013.

- PDS Search Service Software Requirements and Design Document (SRD/SDD), Version 1.0, September 1, 2013.

- PDS Search Scenarios, Version 1.0, September 1, 2013.

- PDS Search Protocol, Version 1.2, March 21, 2014.

- PDAP Search Protocol, Version 1.0, March 21, 2014.

- PDS Security Service Software Requirements and Design Document (SRD/SDD), Version 1.1, September 1, 2013.

- `PDS Deep Archive Software Requirements and Design Document (SRD/SDD)`_

- `PDS DOI Service Requirements and Design Document (SRD/SDD)`_

.. _plan B19: https://nasa-pds.github.io/releases/19/plan.html
.. _pds4-information-model#1037: https://github.com/NASA-PDS/pds4-information-model/issues/1037
.. _pds4-information-model#1076: https://github.com/NASA-PDS/pds4-information-model/issues/1076
.. _pds4-information-model#1080: https://github.com/NASA-PDS/pds4-information-model/issues/1080
.. _pds4-information-model#1086: https://github.com/NASA-PDS/pds4-information-model/issues/1086
.. _pds4-information-model#1088: https://github.com/NASA-PDS/pds4-information-model/issues/1088
.. _pds4-information-model#1092: https://github.com/NASA-PDS/pds4-information-model/issues/1092
.. _pds4-information-model#1094: https://github.com/NASA-PDS/pds4-information-model/issues/1094
.. _pds4-information-model#1096: https://github.com/NASA-PDS/pds4-information-model/issues/1096
.. _pds4-information-model#1101: https://github.com/NASA-PDS/pds4-information-model/issues/1101
.. _pds4-information-model#1102: https://github.com/NASA-PDS/pds4-information-model/issues/1102
.. _pds4-information-model#1104: https://github.com/NASA-PDS/pds4-information-model/issues/1104
.. _cloud-ops#34: https://github.com/NASA-PDS/cloud-ops/issues/34
.. _cloud-ops#70: https://github.com/NASA-PDS/cloud-ops/issues/70
.. _cloud-ops#71: https://github.com/NASA-PDS/cloud-ops/issues/71
.. _outlaw-tracker#78: https://github.com/NASA-PDS/outlaw-tracker/issues/78
.. _outlaw-tracker#86: https://github.com/NASA-PDS/outlaw-tracker/issues/86
.. _outlaw-tracker#74: https://github.com/NASA-PDS/outlaw-tracker/issues/74
.. _outlaw-tracker#81: https://github.com/NASA-PDS/outlaw-tracker/issues/81
.. _outlaw-tracker#77: https://github.com/NASA-PDS/outlaw-tracker/issues/77
.. _outlaw-tracker#73: https://github.com/NASA-PDS/outlaw-tracker/issues/73
.. _outlaw-tracker#76: https://github.com/NASA-PDS/outlaw-tracker/issues/76
.. _outlaw-tracker#89: https://github.com/NASA-PDS/outlaw-tracker/issues/89
.. _pdc-cds-infra#129: https://github.com/NASA-PDS/pdc-cds-infra/issues/129
.. _pdc-cds-infra#141: https://github.com/NASA-PDS/pdc-cds-infra/issues/141
.. _pdc-cds-infra#154: https://github.com/NASA-PDS/pdc-cds-infra/issues/154
.. _pdc-cds-infra#193: https://github.com/NASA-PDS/pdc-cds-infra/issues/193
.. _pdc-cds-infra#202: https://github.com/NASA-PDS/pdc-cds-infra/issues/202
.. _pdc-cds-infra#203: https://github.com/NASA-PDS/pdc-cds-infra/issues/203
.. _pdc-cds-infra#204: https://github.com/NASA-PDS/pdc-cds-infra/issues/204
.. _pdc-cds-infra#216: https://github.com/NASA-PDS/pdc-cds-infra/issues/216
.. _pdc-cds-infra#223: https://github.com/NASA-PDS/pdc-cds-infra/issues/223
.. _pdc-cds-infra#48: https://github.com/NASA-PDS/pdc-cds-infra/issues/48
.. _pdc-cds-infra#166: https://github.com/NASA-PDS/pdc-cds-infra/issues/166
.. _pdc-cds-infra#44: https://github.com/NASA-PDS/pdc-cds-infra/issues/44
.. _pdc-cds-infra#121: https://github.com/NASA-PDS/pdc-cds-infra/issues/121
.. _pdc-tenant-infra#27: https://github.com/NASA-PDS/pdc-tenant-infra/issues/27
.. _pdc-tenant-infra#45: https://github.com/NASA-PDS/pdc-tenant-infra/issues/45
.. _pdc-tenant-infra#46: https://github.com/NASA-PDS/pdc-tenant-infra/issues/46
.. _pdc-tenant-infra#47: https://github.com/NASA-PDS/pdc-tenant-infra/issues/47
.. _pdc-tenant-infra#48: https://github.com/NASA-PDS/pdc-tenant-infra/issues/48
.. _pdc-tenant-infra#50: https://github.com/NASA-PDS/pdc-tenant-infra/issues/50
.. _pdc-tenant-infra#51: https://github.com/NASA-PDS/pdc-tenant-infra/issues/51
.. _pdc-tenant-infra#54: https://github.com/NASA-PDS/pdc-tenant-infra/issues/54
.. _pdc-tenant-infra#80: https://github.com/NASA-PDS/pdc-tenant-infra/issues/80
.. _pdc-tenant-infra#30: https://github.com/NASA-PDS/pdc-tenant-infra/issues/30
.. _pdc-tenant-infra#72: https://github.com/NASA-PDS/pdc-tenant-infra/issues/72
.. _pdc-tenant-infra#32: https://github.com/NASA-PDS/pdc-tenant-infra/issues/32
.. _pdc-tenant-infra#29: https://github.com/NASA-PDS/pdc-tenant-infra/issues/29
.. _pdc-tf-modules#51: https://github.com/NASA-PDS/pdc-tf-modules/issues/51
.. _pdc-tf-modules#53: https://github.com/NASA-PDS/pdc-tf-modules/issues/53
.. _pdc-tf-modules#60: https://github.com/NASA-PDS/pdc-tf-modules/issues/60
.. _data-upload-manager#391: https://github.com/NASA-PDS/data-upload-manager/issues/391
.. _data-upload-manager#390: https://github.com/NASA-PDS/data-upload-manager/issues/390
.. _data-upload-manager#384: https://github.com/NASA-PDS/data-upload-manager/issues/384
.. _data-upload-manager#387: https://github.com/NASA-PDS/data-upload-manager/issues/387
.. _data-upload-manager#410: https://github.com/NASA-PDS/data-upload-manager/issues/410
.. _data-upload-manager#392: https://github.com/NASA-PDS/data-upload-manager/issues/392
.. _data-upload-manager#399: https://github.com/NASA-PDS/data-upload-manager/issues/399
.. _data-upload-manager#412: https://github.com/NASA-PDS/data-upload-manager/issues/412
.. _deep-archive#258: https://github.com/NASA-PDS/deep-archive/issues/258
.. _deep-archive#260: https://github.com/NASA-PDS/deep-archive/issues/260
.. _ldd-gen-action#10: https://github.com/NASA-PDS/ldd-gen-action/issues/10
.. _pdsen-maven-parent#69: https://github.com/NASA-PDS/pdsen-maven-parent/issues/69
.. _roundup-action#194: https://github.com/NASA-PDS/roundup-action/issues/194
.. _roundup-action#182: https://github.com/NASA-PDS/roundup-action/issues/182
.. _nucleus#178: https://github.com/NASA-PDS/nucleus/issues/178
.. _nucleus#207: https://github.com/NASA-PDS/nucleus/issues/207
.. _nucleus#225: https://github.com/NASA-PDS/nucleus/issues/225
.. _nucleus#231: https://github.com/NASA-PDS/nucleus/issues/231
.. _nucleus#222: https://github.com/NASA-PDS/nucleus/issues/222
.. _o11y-cloudfront-batch#146: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/146
.. _o11y-cloudfront-batch#107: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/107
.. _o11y-cloudfront-batch#121: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/121
.. _o11y-cloudfront-batch#53: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/53
.. _o11y-cloudfront-batch#112: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/112
.. _o11y-platform#40: https://github.com/NASA-PDS/o11y-platform/issues/40
.. _o11y-platform#43: https://github.com/NASA-PDS/o11y-platform/issues/43
.. _pds4-context-products#101: https://github.com/NASA-PDS/pds4-context-products/issues/101
.. _pds4-context-products#130: https://github.com/NASA-PDS/pds4-context-products/issues/130
.. _pds4-information-model#1017: https://github.com/NASA-PDS/pds4-information-model/issues/1017
.. _pds4-information-model#1102: https://github.com/NASA-PDS/pds4-information-model/issues/1102
.. _pds4-information-model#1101: https://github.com/NASA-PDS/pds4-information-model/issues/1101
.. _pds4-information-model#1086: https://github.com/NASA-PDS/pds4-information-model/issues/1086
.. _pds4-information-model#1026: https://github.com/NASA-PDS/pds4-information-model/issues/1026
.. _pds4-information-model#1112: https://github.com/NASA-PDS/pds4-information-model/issues/1112
.. _pds4-information-model#1113: https://github.com/NASA-PDS/pds4-information-model/issues/1113
.. _pds4-information-model#1114: https://github.com/NASA-PDS/pds4-information-model/issues/1114
.. _pds4-information-model#1115: https://github.com/NASA-PDS/pds4-information-model/issues/1115
.. _pds4-information-model#1117: https://github.com/NASA-PDS/pds4-information-model/issues/1117
.. _pds4-information-model#1094: https://github.com/NASA-PDS/pds4-information-model/issues/1094
.. _pds4-information-model#1076: https://github.com/NASA-PDS/pds4-information-model/issues/1076
.. _pds4-information-model#1037: https://github.com/NASA-PDS/pds4-information-model/issues/1037
.. _pds4-information-model#1096: https://github.com/NASA-PDS/pds4-information-model/issues/1096
.. _pds4-information-model#1079: https://github.com/NASA-PDS/pds4-information-model/issues/1079
.. _pds4-information-model#1098: https://github.com/NASA-PDS/pds4-information-model/issues/1098
.. _pds4-information-model#1109: https://github.com/NASA-PDS/pds4-information-model/issues/1109
.. _pds4-information-model#1097: https://github.com/NASA-PDS/pds4-information-model/issues/1097
.. _pds4-jparser#230: https://github.com/NASA-PDS/pds4-jparser/issues/230
.. _pds4-jparser#52: https://github.com/NASA-PDS/pds4-jparser/issues/52
.. _pds4-jparser#98: https://github.com/NASA-PDS/pds4-jparser/issues/98
.. _pds4-jparser#15: https://github.com/NASA-PDS/pds4-jparser/issues/15
.. _registry#517: https://github.com/NASA-PDS/registry/issues/517
.. _registry#607: https://github.com/NASA-PDS/registry/issues/607
.. _registry#609: https://github.com/NASA-PDS/registry/issues/609
.. _registry#615: https://github.com/NASA-PDS/registry/issues/615
.. _registry#620: https://github.com/NASA-PDS/registry/issues/620
.. _registry#630: https://github.com/NASA-PDS/registry/issues/630
.. _registry#582: https://github.com/NASA-PDS/registry/issues/582
.. _registry#608: https://github.com/NASA-PDS/registry/issues/608
.. _registry-api#768: https://github.com/NASA-PDS/registry-api/issues/768
.. _registry-api#832: https://github.com/NASA-PDS/registry-api/issues/832
.. _registry-api#830: https://github.com/NASA-PDS/registry-api/issues/830
.. _registry-api#829: https://github.com/NASA-PDS/registry-api/issues/829
.. _registry-api#788: https://github.com/NASA-PDS/registry-api/issues/788
.. _registry-api#860: https://github.com/NASA-PDS/registry-api/issues/860
.. _registry-api#759: https://github.com/NASA-PDS/registry-api/issues/759
.. _registry-legacy-solr#301: https://github.com/NASA-PDS/registry-legacy-solr/issues/301
.. _registry-legacy-solr#293: https://github.com/NASA-PDS/registry-legacy-solr/issues/293
.. _registry-legacy-solr#261: https://github.com/NASA-PDS/registry-legacy-solr/issues/261
.. _registry-legacy-solr#296: https://github.com/NASA-PDS/registry-legacy-solr/issues/296
.. _registry-legacy-solr#299: https://github.com/NASA-PDS/registry-legacy-solr/issues/299
.. _registry-legacy-solr#300: https://github.com/NASA-PDS/registry-legacy-solr/issues/300
.. _registry-legacy-solr#307: https://github.com/NASA-PDS/registry-legacy-solr/issues/307
.. _registry-legacy-solr#286: https://github.com/NASA-PDS/registry-legacy-solr/issues/286
.. _registry-legacy-solr#292: https://github.com/NASA-PDS/registry-legacy-solr/issues/292
.. _registry-legacy-solr#317: https://github.com/NASA-PDS/registry-legacy-solr/issues/317
.. _registry-legacy-solr#315: https://github.com/NASA-PDS/registry-legacy-solr/issues/315
.. _registry-legacy-solr#318: https://github.com/NASA-PDS/registry-legacy-solr/issues/318
.. _registry-loader#147: https://github.com/NASA-PDS/registry-loader/issues/147
.. _registry-loader#169: https://github.com/NASA-PDS/registry-loader/issues/169
.. _registry-loader#179: https://github.com/NASA-PDS/registry-loader/issues/179
.. _registry-loader#160: https://github.com/NASA-PDS/registry-loader/issues/160
.. _registry-loader#188: https://github.com/NASA-PDS/registry-loader/issues/188
.. _registry-loader#157: https://github.com/NASA-PDS/registry-loader/issues/157
.. _registry-sweepers#289: https://github.com/NASA-PDS/registry-sweepers/issues/289
.. _registry-sweepers#312: https://github.com/NASA-PDS/registry-sweepers/issues/312
.. _registry-sweepers#284: https://github.com/NASA-PDS/registry-sweepers/issues/284
.. _.github#23: https://github.com/NASA-PDS/.github/issues/23
.. _lasso-issues#75: https://github.com/NASA-PDS/lasso-issues/issues/75
.. _lasso-issues#71: https://github.com/NASA-PDS/lasso-issues/issues/71
.. _lasso-requirements#3: https://github.com/NASA-PDS/lasso-requirements/issues/3
.. _systems-engineering#159: https://github.com/NASA-PDS/systems-engineering/issues/159
.. _systems-engineering#165: https://github.com/NASA-PDS/systems-engineering/issues/165
.. _systems-engineering#173: https://github.com/NASA-PDS/systems-engineering/issues/173
.. _systems-engineering#177: https://github.com/NASA-PDS/systems-engineering/issues/177
.. _systems-engineering#197: https://github.com/NASA-PDS/systems-engineering/issues/197
.. _systems-engineering#198: https://github.com/NASA-PDS/systems-engineering/issues/198
.. _systems-engineering#199: https://github.com/NASA-PDS/systems-engineering/issues/199
.. _systems-engineering#200: https://github.com/NASA-PDS/systems-engineering/issues/200
.. _systems-engineering#201: https://github.com/NASA-PDS/systems-engineering/issues/201
.. _validate#1696: https://github.com/NASA-PDS/validate/issues/1696
.. _validate#1684: https://github.com/NASA-PDS/validate/issues/1684
.. _validate#1632: https://github.com/NASA-PDS/validate/issues/1632
.. _validate#1738: https://github.com/NASA-PDS/validate/issues/1738
.. _validate#1726: https://github.com/NASA-PDS/validate/issues/1726
.. _validate#1656: https://github.com/NASA-PDS/validate/issues/1656
.. _validate#1735: https://github.com/NASA-PDS/validate/issues/1735
.. _validate#1691: https://github.com/NASA-PDS/validate/issues/1691
.. _validate#1687: https://github.com/NASA-PDS/validate/issues/1687
.. _validate#1698: https://github.com/NASA-PDS/validate/issues/1698
.. _validate#1713: https://github.com/NASA-PDS/validate/issues/1713
.. _validate#1620: https://github.com/NASA-PDS/validate/issues/1620
.. _validate#150: https://github.com/NASA-PDS/validate/issues/150
.. _EdWG#53: https://github.com/NASA-PDS/EdWG/issues/53
.. _EdWG#140: https://github.com/NASA-PDS/EdWG/issues/140
.. _portal#167: https://github.com/NASA-PDS/portal/issues/167
.. _portal#164: https://github.com/NASA-PDS/portal/issues/164
.. _portal#166: https://github.com/NASA-PDS/portal/issues/166
.. _portal-drupal#186: https://github.com/NASA-PDS/portal-drupal/issues/186
.. _portal-drupal#190: https://github.com/NASA-PDS/portal-drupal/issues/190
.. _portal-drupal#170: https://github.com/NASA-PDS/portal-drupal/issues/170
.. _portal-drupal#194: https://github.com/NASA-PDS/portal-drupal/issues/194
.. _portal-drupal#197: https://github.com/NASA-PDS/portal-drupal/issues/197
.. _portal-drupal#196: https://github.com/NASA-PDS/portal-drupal/issues/196
.. _portal-drupal#22: https://github.com/NASA-PDS/portal-drupal/issues/22
.. _portal-infra#189: https://github.com/NASA-PDS/portal-infra/issues/189
.. _portal-infra#180: https://github.com/NASA-PDS/portal-infra/issues/180
.. _portal-infra#192: https://github.com/NASA-PDS/portal-infra/issues/192
.. _portal-infra#176: https://github.com/NASA-PDS/portal-infra/issues/176
.. _portal-search#30: https://github.com/NASA-PDS/portal-search/issues/30
.. _portal-search#31: https://github.com/NASA-PDS/portal-search/issues/31
.. _Software Release Summary (B19): https://nasa-pds.github.io/releases/19/index.html
.. _PDS Standalone: https://nasa-pds.github.io/releases/11.1/index.html#standalone-tools-and-libraries
.. _PDS Discipline Nodes: https://nasa-pds.github.io/releases/11.1/index.html#discipline-node-services
.. _PDS Engineering Node Only: https://nasa-pds.github.io/releases/11.1/index.html#enineering-node-services
.. _PDS Deep Archive Software Requirements and Design Document (SRD/SDD): https://github.com/NASA-PDS/pds-deep-archive/blob/master/docs/pds4_nssdca_delivery_design_20191219.docx
.. _PDS DOI Service Requirements and Design Document (SRD/SDD): https://github.com/NASA-PDS/pds-doi-service/blob/master/docs/design/pds-doi-service-srd.md