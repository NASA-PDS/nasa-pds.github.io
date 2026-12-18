========================================
Release Description Document (Build B18)
========================================
This release of the PDS4 System is intended as an operational release of the system components to date.
The original plan for this release can be found here: `plan B18`_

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
| `pds4-information-model#1065`_ | CCB-91: Add more units of Rate: megabits/s and gigabits/s                                      |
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
PDS Software Working Group (see `Plan B18`_).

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


`cloud-ops#6`_ FY26 Q2 Cost Model Review
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------+-----------------+---------------------------+
| Issue                                    | I&T Status      | Priority / Bug Severity   |
+==========================================+=================+===========================+
| `cloud-ops#6`_ FY26 Q2 Cost Model Review | |:blue_circle:| | unknown                   |
+------------------------------------------+-----------------+---------------------------+


`cloud-ops#7`_ FY26 Q3 Cost Model Review
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------+-----------------+---------------------------+
| Issue                                    | I&T Status      | Priority / Bug Severity   |
+==========================================+=================+===========================+
| `cloud-ops#7`_ FY26 Q3 Cost Model Review | |:blue_circle:| | unknown                   |
+------------------------------------------+-----------------+---------------------------+


`cloud-ops#8`_ Develop Overall Budget Thresholds and Triggers
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                         | I&T Status      | Priority / Bug Severity   |
+===============================================================+=================+===========================+
| `cloud-ops#8`_ Develop Overall Budget Thresholds and Triggers | |:blue_circle:| | unknown                   |
+---------------------------------------------------------------+-----------------+---------------------------+


`cloud-ops#9`_ LROC Operational Readiness Testing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------+-----------------+---------------------------+
| Issue                                             | I&T Status      | Priority / Bug Severity   |
+===================================================+=================+===========================+
| `cloud-ops#9`_ LROC Operational Readiness Testing | |:blue_circle:| | unknown                   |
+---------------------------------------------------+-----------------+---------------------------+


`cloud-ops#10`_ Onboarding Phase 1: Launch - LROC Go-Live
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------+-----------------+---------------------------+
| Issue                                                     | I&T Status      | Priority / Bug Severity   |
+===========================================================+=================+===========================+
| `cloud-ops#10`_ Onboarding Phase 1: Launch - LROC Go-Live | |:blue_circle:| | unknown                   |
+-----------------------------------------------------------+-----------------+---------------------------+


`cloud-ops#16`_ [LROC] Transition LROC data to Public Release
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                         | I&T Status      | Priority / Bug Severity   |
+===============================================================+=================+===========================+
| `cloud-ops#16`_ [LROC] Transition LROC data to Public Release | |:blue_circle:| | unknown                   |
+---------------------------------------------------------------+-----------------+---------------------------+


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

+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                      | I&T Status        | Priority / Bug Severity   |
+============================================================================================================================================================+===================+===========================+
| `outlaw-tracker#54`_ [NASA-PDS/registry-common] CVE-2026-40542: httpclient5 SCRAM-SHA-256 mutual auth bypass                                               | |:blue_circle:|   | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#50`_ [registry-legacy-solr] commons-lang3 does not meet minimum secure version 3.18.0                                                      | |:blue_circle:|   | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#39`_ [registry-loader] log4j-core/commons-lang runtime CVEs — upgrade required                                                             | |:blue_circle:|   | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#66`_ [planetarydata.org] PHP 8.2.31 vulnerable to CVE-2026-14355 (upgrade to 8.2.32)                                                       | |:green_circle:|  | s.high                    |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#28`_ [s3-browser-cloudfront] webpack build toolchain: multiple CVEs in dev-scope deps (19 alerts)                                          | |:blue_circle:|   | s.low                     |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#29`_ [s3-browser-cloudfront] dompurify: multiple XSS bypass CVEs in active sanitization layer (17 alerts)                                  | |:blue_circle:|   | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#26`_ [s3-browser-cloudfront] node-forge: cryptographic CVEs in dev build dep (CVE-2026-33895, -33894, -33896, CVE-2025-66030)              | |:blue_circle:|   | s.low                     |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#65`_ [pds-engineering.jpl.nasa.gov] PHP 8.2.31 vulnerable to CVE-2026-14355 (upgrade to 8.2.32)                                            | |:green_circle:|  | s.high                    |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#47`_ [NASA-PDS/portal-legacy] Web:S5725: Missing Subresource Integrity (SRI) checks on versioned external resources (AZ7Ri9snHrNUCHtbRcRP) | |:blue_circle:|   | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#17`_ [pds-tf-modules] S3 bucket module missing access logging configuration                                                                | |:blue_circle:|   | s.medium                  |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#58`_ [NASA-PDS/portal-engineering] pds-engineering.jpl.nasa.gov susceptible to CVE-2026-63030 WordPress REST API RCE                       | |:green_circle:|  | s.critical                |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#46`_ [NASA-PDS/registry-api] VDP-2943: Query parameter names not sanitized in error responses, enabling reflected XSS                      | |:yellow_circle:| | s.critical                |
+------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-----------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                             | I&T Status        | Priority / Bug Severity   |
+===================================================================================================================================+===================+===========================+
| `outlaw-tracker#53`_ [NASA-PDS/portal-drupal] CVE-2026-46633: PHP code injection via twig/twig {% use %} template name (CRITICAL) | |:yellow_circle:| | s.high                    |
+-----------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `outlaw-tracker#52`_ [NASA-PDS/registry] CVE-2024-33663: Algorithm confusion in python-jose JWT validation Lambda (CRITICAL)      | |:yellow_circle:| | s.high                    |
+-----------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
`pdc-cds-infra#18`_ Reconcile infrastructure repository boundaries, naming, and standards
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`pdc-cds-infra#81`_ WAF Rate Limiting Phase 2 - Interim Scoping and IP Allow-list Fixes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                   | I&T Status      | Priority / Bug Severity   |
+=========================================================================================+=================+===========================+
| `pdc-cds-infra#81`_ WAF Rate Limiting Phase 2 - Interim Scoping and IP Allow-list Fixes | |:blue_circle:| | p.must-have               |
+-----------------------------------------------------------------------------------------+-----------------+---------------------------+


`pdc-cds-infra#129`_ Deploy Re-usable Email Service for PROD Services (SMTP SES)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                | I&T Status       | Priority / Bug Severity   |
+======================================================================================================+==================+===========================+
| `pdc-cds-infra#78`_ CloudFront access log S3 prefix is missing pdc-cds-infra/ root segment           | |:blue_circle:|  | s.low                     |
+------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `pdc-cds-infra#47`_ Registry terraform does not include nucleus role for accessing OpenSearch        | |:green_circle:| | s.high                    |
+------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `pdc-cds-infra#130`_ pds-logs-<venue> bucket policy missing read access to platform engineer role(s) | |:green_circle:| | s.critical                |
+------------------------------------------------------------------------------------------------------+------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                                                 | I&T Status       | Priority / Bug Severity   |
+=======================================================================================================================================+==================+===========================+
| `pdc-cds-infra#48`_ As a data engineer, I want CloudFront real-time logs integrated with OpenSearch with egress monitoring dashboards | |:green_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `pdc-cds-infra#43`_ As a data engineer, I want CloudFront access logs to use hive-style partitioned prefixes and JSON format          | |:green_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `pdc-cds-infra#67`_ As a PDS Engineer, I want to update our CloudFront configuration to support our Drupal based Web Portal           | |:green_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `pdc-cds-infra#44`_ As a data engineer, I want CloudFront real-time logs enabled for pds-main distribution                            | |:green_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `pdc-cds-infra#111`_ As a Platform Engineer, I want to manually shut off access to a data set during off hours                        | |:green_circle:| | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `pdc-cds-infra#121`_ As an operator, I want to manage an IP/subnet blocklist to block suspected bots without WAF access               | |:blue_circle:|  | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                       | I&T Status        | Priority / Bug Severity   |
+=============================================================================================================================+===================+===========================+
| `pdc-cds-infra#67`_ As a PDS Engineer, I want to update our CloudFront configuration to support our Drupal based Web Portal | |:green_circle:|  | p.must-have               |
+-----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `pdc-cds-infra#136`_ Publish `pds-logs-<venue>` bucket ARN/name to SSM for cross-component consumption                      | |:yellow_circle:| | p.should-have             |
+-----------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
Enhancements
^^^^^^^^^^^^

+------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                | I&T Status      | Priority / Bug Severity   |
+======================================================================================================+=================+===========================+
| `pdc-tf-modules#41`_ Update module READMEs to document tested vs untested status and known consumers | |:blue_circle:| | p.must-have               |
+------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Planetary-data-cloud
~~~~~~~~~~~~~~~~~~~~
*PDS Cloud Migration documentation, issue, tracking and simple tools for assisting in the PDS hybrid cloud study and migration efforts.*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/planetary-data-cloud#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/planetary-data-cloud>`_
     - `Issue Tracking <https://github.com/NASA-PDS/planetary-data-cloud/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/planetary-data-cloud/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/planetary-data-cloud/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/planetary-data-cloud/releases>`_ 


Planned Updates
+++++++++++++++
`planetary-data-cloud#157`_ Egress Management Strategy Phase 1 - Throttling and Monitoring
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                      | I&T Status      | Priority / Bug Severity   |
+============================================================================================+=================+===========================+
| `planetary-data-cloud#157`_ Egress Management Strategy Phase 1 - Throttling and Monitoring | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------------------+-----------------+---------------------------+


`planetary-data-cloud#166`_ Update Data Backup Plan to Include OpenSearch and Cognito
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`planetary-data-cloud#179`_ Develop Onboarding and Pilot Project Cost Model
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`planetary-data-cloud#195`_ PDC Role Definitions: Manual Deployment of IMG EN Platform Roles
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                        | I&T Status      | Priority / Bug Severity   |
+==============================================================================================+=================+===========================+
| `planetary-data-cloud#195`_ PDC Role Definitions: Manual Deployment of IMG EN Platform Roles | |:blue_circle:| | unknown                   |
+----------------------------------------------------------------------------------------------+-----------------+---------------------------+


`planetary-data-cloud#200`_ Setup Automated Notifications for ECR Vulnerabilities
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`planetary-data-cloud#205`_ Support PDC Migration to SCIP
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------+-----------------+---------------------------+
| Issue                                                     | I&T Status      | Priority / Bug Severity   |
+===========================================================+=================+===========================+
| `planetary-data-cloud#205`_ Support PDC Migration to SCIP | |:blue_circle:| | unknown                   |
+-----------------------------------------------------------+-----------------+---------------------------+


`planetary-data-cloud#207`_ Data Storage Management Strategy Phase 1 - Tool Trade, Dashboards, Thresholds, Alerts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                             | I&T Status      | Priority / Bug Severity   |
+===================================================================================================================+=================+===========================+
| `planetary-data-cloud#207`_ Data Storage Management Strategy Phase 1 - Tool Trade, Dashboards, Thresholds, Alerts | |:blue_circle:| | unknown                   |
+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+


`planetary-data-cloud#216`_ 2026 Annual End of Life Review
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                      | I&T Status      | Priority / Bug Severity   |
+============================================================+=================+===========================+
| `planetary-data-cloud#216`_ 2026 Annual End of Life Review | |:blue_circle:| | p.should-have             |
+------------------------------------------------------------+-----------------+---------------------------+


`planetary-data-cloud#220`_ B18 Bi-annual Cloud Resource Housekeeping
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                 | I&T Status      | Priority / Bug Severity   |
+=======================================================================+=================+===========================+
| `planetary-data-cloud#220`_ B18 Bi-annual Cloud Resource Housekeeping | |:blue_circle:| | unknown                   |
+-----------------------------------------------------------------------+-----------------+---------------------------+


`planetary-data-cloud#222`_ Create PDS Cloud Migration Roll-Up Dashboard Across All Nodes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`planetary-data-cloud#227`_ PDC Role Definitions: Initial manual deployment of en-platform-engineer Role in CDS-Test and CDS-Prod (SCIP Architecture)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                                                                 | I&T Status      | Priority / Bug Severity   |
+=======================================================================================================================================================+=================+===========================+
| `planetary-data-cloud#227`_ PDC Role Definitions: Initial manual deployment of en-platform-engineer Role in CDS-Test and CDS-Prod (SCIP Architecture) | |:blue_circle:| | p.must-have               |
+-------------------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+


`planetary-data-cloud#233`_ PDC Role Definitions: EN Platform Engineer Role in Each Tenant Account (Prod Only)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`planetary-data-cloud#234`_ PDC Role Definitions: Tenant Data Engineer Roles in PDS-CDS Account (dev/test/prod)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`planetary-data-cloud#235`_ PDC Role Definitions: Tenant Data Engineer Role in Each Tenant Account (Prod Only)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`planetary-data-cloud#249`_ Egress and Storage Management Strategy Phase 2 - Enterprise Reusable Terraform Modules
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                              | I&T Status      | Priority / Bug Severity   |
+====================================================================================================================+=================+===========================+
| `planetary-data-cloud#249`_ Egress and Storage Management Strategy Phase 2 - Enterprise Reusable Terraform Modules | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+


`planetary-data-cloud#284`_ Onboard IMG to PDC
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------+-----------------+---------------------------+
| Issue                                          | I&T Status      | Priority / Bug Severity   |
+================================================+=================+===========================+
| `planetary-data-cloud#284`_ Onboard IMG to PDC | |:blue_circle:| | unknown                   |
+------------------------------------------------+-----------------+---------------------------+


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
`data-upload-manager#349`_ B18 DUM Support:  High Priority Enhancements / Bug Fixes / Tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------------------------------+------------------+---------+---------------------------+
| Issue                                                                                                | I&T Status       | Level   | Priority / Bug Severity   |
+======================================================================================================+==================+=========+===========================+
| `data-upload-manager#365`_ DUM does not verify file path for weblog uploads                          | |:blue_circle:|  | bug     | s.medium                  |
+------------------------------------------------------------------------------------------------------+------------------+---------+---------------------------+
| `data-upload-manager#368`_ DUM does not have clear output for unauthorized users (of weblog uploads) | |:green_circle:| | bug     | s.medium                  |
+------------------------------------------------------------------------------------------------------+------------------+---------+---------------------------+
| `data-upload-manager#387`_ DUM does not upload weblogs on Windows OS                                 | |:green_circle:| | bug     | s.high                    |
+------------------------------------------------------------------------------------------------------+------------------+---------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                    | I&T Status       | Priority / Bug Severity   |
+==========================================================================================================+==================+===========================+
| `data-upload-manager#352`_ DUM v2.4.2 CloudWatch Logs SerializationException Errors                      | |:blue_circle:|  | s.medium                  |
+----------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `data-upload-manager#358`_ Ingress path resolution does not prune excluded directories before traversal  | |:blue_circle:|  | s.medium                  |
+----------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `data-upload-manager#392`_ Dry run actually ran when placed at the end of the command list               | |:green_circle:| | s.high                    |
+----------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `data-upload-manager#390`_ DUM does not run correctly on Windows OS due to multiple compatibility issues | |:blue_circle:|  | s.high                    |
+----------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `data-upload-manager#361`_ Follow-up: address Copilot code quality findings from PR #356                 | |:blue_circle:|  | s.medium                  |
+----------------------------------------------------------------------------------------------------------+------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                       | I&T Status       | Priority / Bug Severity   |
+=============================================================================================================+==================+===========================+
| `data-upload-manager#382`_ As an EN/node operator, I want clear documentation of the DUM onboarding process | |:green_circle:| | p.must-have               |
+-------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `data-upload-manager#366`_ As a node, I want clear documentation on uploading weblogs                       | |:blue_circle:|  | unknown                   |
+-------------------------------------------------------------------------------------------------------------+------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                             | I&T Status      | Priority / Bug Severity   |
+===================================================================================================================+=================+===========================+
| `data-upload-manager#380`_ As a node, I want clarity regarding local and destination paths when uploading weblogs | |:blue_circle:| | s.low                     |
+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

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

+-------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                 | I&T Status      | Priority / Bug Severity   |
+=======================================================================================================+=================+===========================+
| `deep-archive#255`_ pds-deep-registry-archive does not return data products due to API / Registry bug | |:blue_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Component: Devops
-----------------
*DevOps tools, CI/CD pipelines, and automation infrastructure*

--------

Devops
~~~~~~
*Parent repo for PDS DevOps activities*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/devops#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/devops>`_
     - `Issue Tracking <https://github.com/NASA-PDS/devops/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/devops/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/devops/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/devops/releases>`_ 


Planned Updates
+++++++++++++++
`devops#86`_ Sync TF Module Documentation and WAF Configurations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                            | I&T Status      | Priority / Bug Severity   |
+==================================================================+=================+===========================+
| `devops#86`_ Sync TF Module Documentation and WAF Configurations | |:blue_circle:| | unknown                   |
+------------------------------------------------------------------+-----------------+---------------------------+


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

+----------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                  | I&T Status      | Priority / Bug Severity   |
+========================================================================================+=================+===========================+
| `roundup-action#179`_ Stable Roundup Action resulted in "divergent branches" git error | |:blue_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------+-----------------+---------------------------+

Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                           | I&T Status        | Priority / Bug Severity   |
+=================================================================================================================================+===================+===========================+
| `roundup-action#182`_ Add Alpine edge community repo to support openjdk25 and other edge packages                               | |:yellow_circle:| | p.should-have             |
+---------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `roundup-action#170`_ As a developer, I want Maven builds to always force re-resolution of previously failed artifact downloads | |:yellow_circle:| | p.should-have             |
+---------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: DOI Service
----------------------
*Digital Object Identifier (DOI) service for PDS data products*

--------

Component: Integration And Testing
----------------------------------
*Integration and testing infrastructure*

--------

System-i-n-t
~~~~~~~~~~~~
*Repo for PDS EN System I&T scripts and issue tracking*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/system-i-n-t#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/system-i-n-t>`_
     - `Issue Tracking <https://github.com/NASA-PDS/system-i-n-t/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/system-i-n-t/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/system-i-n-t/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/system-i-n-t/releases>`_ 


Planned Updates
+++++++++++++++
`system-i-n-t#76`_ B17 dLDD Integration & Test
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------+-----------------+---------------------------+
| Issue                                          | I&T Status      | Priority / Bug Severity   |
+================================================+=================+===========================+
| `system-i-n-t#76`_ B17 dLDD Integration & Test | |:blue_circle:| | unknown                   |
+------------------------------------------------+-----------------+---------------------------+


`system-i-n-t#77`_ B17 Standards Document Review
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------+-----------------+---------------------------+
| Issue                                            | I&T Status      | Priority / Bug Severity   |
+==================================================+=================+===========================+
| `system-i-n-t#77`_ B17 Standards Document Review | |:blue_circle:| | unknown                   |
+--------------------------------------------------+-----------------+---------------------------+


`system-i-n-t#78`_ B17 System Integration & Test 
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------+-----------------+---------------------------+
| Issue                                            | I&T Status      | Priority / Bug Severity   |
+==================================================+=================+===========================+
| `system-i-n-t#78`_ B17 System Integration & Test | |:blue_circle:| | unknown                   |
+--------------------------------------------------+-----------------+---------------------------+


`system-i-n-t#79`_ B17 Information Model I&T
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------+-----------------+---------------------------+
| Issue                                        | I&T Status      | Priority / Bug Severity   |
+==============================================+=================+===========================+
| `system-i-n-t#79`_ B17 Information Model I&T | |:blue_circle:| | unknown                   |
+----------------------------------------------+-----------------+---------------------------+


`system-i-n-t#80`_ B17 Delivery & Deployment Review (DDR)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------+-----------------+---------------------------+
| Issue                                                     | I&T Status      | Priority / Bug Severity   |
+===========================================================+=================+===========================+
| `system-i-n-t#80`_ B17 Delivery & Deployment Review (DDR) | |:blue_circle:| | unknown                   |
+-----------------------------------------------------------+-----------------+---------------------------+


`system-i-n-t#81`_ B17 Deployment and Release
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------+-----------------+---------------------------+
| Issue                                         | I&T Status      | Priority / Bug Severity   |
+===============================================+=================+===========================+
| `system-i-n-t#81`_ B17 Deployment and Release | |:blue_circle:| | unknown                   |
+-----------------------------------------------+-----------------+---------------------------+


`system-i-n-t#82`_ B18 dLDD Integration & Test
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------+-----------------+---------------------------+
| Issue                                          | I&T Status      | Priority / Bug Severity   |
+================================================+=================+===========================+
| `system-i-n-t#82`_ B18 dLDD Integration & Test | |:blue_circle:| | unknown                   |
+------------------------------------------------+-----------------+---------------------------+


`system-i-n-t#83`_ B18 Standards Document Review
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`system-i-n-t#84`_ B18 System Integration & Test 
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`system-i-n-t#85`_ B18 Information Model I&T
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------+-----------------+---------------------------+
| Issue                                        | I&T Status      | Priority / Bug Severity   |
+==============================================+=================+===========================+
| `system-i-n-t#85`_ B18 Information Model I&T | |:blue_circle:| | unknown                   |
+----------------------------------------------+-----------------+---------------------------+


`system-i-n-t#86`_ B18 Delivery & Deployment Review (DDR)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`system-i-n-t#87`_ B18 Deployment and Release
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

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
`nucleus#128`_ [SBN] CSS: Onboard SBN Team to Monitor Nucleus Processing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#138`_ [IMG] Onboard IMG Team to Monitor Nucleus LRO Processing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#144`_ Develop Test Framework for Nucleus
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#178`_ Design and Implement PDS Common Logging Libraries for Java and Python
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#184`_ Update DAG Update Process And Deployment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#198`_ Implement Nucleus Disaster Recovery Strategy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`nucleus#202`_ B18 Nucleus Support: High Priority Enhancements / Bug Fixes / Tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                              | I&T Status      | Priority / Bug Severity   |
+====================================================================================+=================+===========================+
| `nucleus#202`_ B18 Nucleus Support: High Priority Enhancements / Bug Fixes / Tasks | |:blue_circle:| | unknown                   |
+------------------------------------------------------------------------------------+-----------------+---------------------------+


`nucleus#207`_ Develop naming guideline for Airflow DAGs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
`o11y-cloudfront-batch#63`_ Onboard Nodes to Upload Web Logs With DUM
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                 | I&T Status      | Priority / Bug Severity   |
+=======================================================================+=================+===========================+
| `o11y-cloudfront-batch#63`_ Onboard Nodes to Upload Web Logs With DUM | |:blue_circle:| | unknown                   |
+-----------------------------------------------------------------------+-----------------+---------------------------+


`o11y-cloudfront-batch#70`_ Upgrade logstash config to support CloudFront logs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| Issue                                                                                                                                    | I&T Status       | Level       | Priority / Bug Severity   |
+==========================================================================================================================================+==================+=============+===========================+
| `o11y-cloudfront-batch#71`_ As a CloudOps Engineer, I want to ingest and parse CloudFront access logs in legacy W3C tab-delimited format | |:green_circle:| | requirement | p.must-have               |
+------------------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+


Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                                | I&T Status       | Priority / Bug Severity   |
+======================================================================================================================+==================+===========================+
| `o11y-cloudfront-batch#53`_ As a user, I want to automatically deploy all cloudfront batch observability components  | |:blue_circle:|  | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `o11y-cloudfront-batch#75`_ As a CloudOps Engineer, I want to ingest and parse CloudFront access logs in JSON format | |:green_circle:| | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+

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

+-------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| Issue                                                                               | I&T Status      | Level       | Priority / Bug Severity   |
+=====================================================================================+=================+=============+===========================+
| `o11y-platform#22`_ Move Firehose→OpenSearch VPC ingress rule back to o11y-platform | |:blue_circle:| | enhancement | p.must-have               |
+-------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+


--------

Component: Operations
---------------------
*PDS Engineering Node operations and issue tracking*

--------

En-ops-utils
~~~~~~~~~~~~
*None*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/en-ops-utils#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/en-ops-utils>`_
     - `Issue Tracking <https://github.com/NASA-PDS/en-ops-utils/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/en-ops-utils/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/en-ops-utils/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/en-ops-utils/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                    | I&T Status        | Priority / Bug Severity   |
+==========================================================================================================================+===================+===========================+
| `en-ops-utils#19`_ As a user, I want to verify deprecated context product LIDs have been removed from the PDS Search API | |:yellow_circle:| | unknown                   |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `en-ops-utils#18`_ As a user, I want to verify context product version_id matches filename version suffix                | |:yellow_circle:| | unknown                   |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `en-ops-utils#16`_ As a steward, I want auto-generated LDD release PRs to include a reviewer checklist                   | |:yellow_circle:| | p.should-have             |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
`pds4-context-products#85`_ Cleanup Deprecated Context Products from API and Web Portal
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------+---------------------------+
| Issue                                                                                                                                        | I&T Status      | Level   | Priority / Bug Severity   |
+==============================================================================================================================================+=================+=========+===========================+
| `pds4-context-products#84`_ Chandrayaan-1 NASA PDS investigation (and maybe instrument host, and instruments?) are not accurately deprecated | |:blue_circle:| | bug     | s.medium                  |
+----------------------------------------------------------------------------------------------------------------------------------------------+-----------------+---------+---------------------------+


Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                              | I&T Status        | Priority / Bug Severity   |
+====================================================================================================================================================+===================+===========================+
| `pds4-context-products#94`_ As a user, I want CI to verify deprecated LIDs are removed from the PDS Search API when lids_deprecated.csv is updated | |:yellow_circle:| | p.should-have             |
+----------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
`pds4-information-model#1014`_ B18 Information Model SCR Implementation and LDDTool Updates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| Issue                                                                                                                         | I&T Status       | Level       | Priority / Bug Severity   |
+===============================================================================================================================+==================+=============+===========================+
| `pds4-information-model#1037`_ CCB-63: International characters / Unicode support for names - IM Update                       | |:green_circle:| | requirement | p.must-have               |
+-------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `pds4-information-model#1047`_ ldd-prov test cases are failing                                                                | |:green_circle:| | bug         | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `pds4-information-model#1059`_ LDDTool does not error when multiple Schematron rules have the same context                    | |:blue_circle:|  | bug         | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `pds4-information-model#1076`_ CCB-90: Add archival_to_native back pointer to reference_type                                  | |:green_circle:| | requirement | p.must-have               |
+-------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `pds4-information-model#1092`_ CCB-89: Incomplete set of Internal_Reference/reference_type in Product_Document                | |:green_circle:| | requirement | p.must-have               |
+-------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `pds4-information-model#1094`_ CCB-97: Product type not specified for Product Context                                         | |:green_circle:| | requirement | p.must-have               |
+-------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `pds4-information-model#1104`_ CCB-65: Modify description attribute to be required in Telescope and Facility Context Products | |:green_circle:| | requirement | p.must-have               |
+-------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+


`pds4-information-model#1015`_ B18 SCR Freeze
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------+-----------------+---------------------------+
| Issue                                         | I&T Status      | Priority / Bug Severity   |
+===============================================+=================+===========================+
| `pds4-information-model#1015`_ B18 SCR Freeze | |:blue_circle:| | unknown                   |
+-----------------------------------------------+-----------------+---------------------------+


`pds4-information-model#1016`_ B18 Information Model Delivery to I&T
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                | I&T Status      | Priority / Bug Severity   |
+======================================================================+=================+===========================+
| `pds4-information-model#1016`_ B18 Information Model Delivery to I&T | |:blue_circle:| | unknown                   |
+----------------------------------------------------------------------+-----------------+---------------------------+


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


Other Updates
+++++++++++++
Bugs
^^^^

+-----------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                     | I&T Status      | Priority / Bug Severity   |
+===========================================================================================================+=================+===========================+
| `pds4-information-model#1067`_ LDDTool should not write Schematron rules for Units of Measure             | |:blue_circle:| | s.low                     |
+-----------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1049`_ lddtool generates confusing error message for Local_Internal_Reference     | |:blue_circle:| | s.low                     |
+-----------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1056`_ Automated generation of PDS Namespace Registry files from CSV update fails | |:blue_circle:| | s.medium                  |
+-----------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1042`_ Radar namespace is not present in namespace registry                       | |:blue_circle:| | s.medium                  |
+-----------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

Requirements
^^^^^^^^^^^^

+------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                    | I&T Status       | Priority / Bug Severity   |
+==========================================================================================+==================+===========================+
| `pds4-information-model#1065`_ CCB-91: Add more units of Rate: megabits/s and gigabits/s | |:green_circle:| | p.must-have               |
+------------------------------------------------------------------------------------------+------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                         | I&T Status      | Priority / Bug Severity   |
+===============================================================================+=================+===========================+
| `pds4-information-model#1038`_ [namespace-registry] add new namespace AV      | |:blue_circle:| | p.must-have               |
+-------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1079`_ [namespace-registry] add new namespace di      | |:blue_circle:| | p.must-have               |
+-------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1040`_ [namespace-registry] add new namespace BOPPS   | |:blue_circle:| | p.must-have               |
+-------------------------------------------------------------------------------+-----------------+---------------------------+
| `pds4-information-model#1082`_ [namespace-registry] add new namespace epncore | |:blue_circle:| | p.must-have               |
+-------------------------------------------------------------------------------+-----------------+---------------------------+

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

+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                             | I&T Status      | Priority / Bug Severity   |
+===================================================================================================================+=================+===========================+
| `pds4-jparser#200`_ RawTableReader readNextLine() treats 0xFF data bytes as EOF due to byte-to-int sign-extension | |:blue_circle:| | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

Requirements
^^^^^^^^^^^^

+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                                                                     | I&T Status        | Priority / Bug Severity   |
+===========================================================================================================================================================================================================+===================+===========================+
| `pds4-jparser#197`_ As a PDS data engineer, I want RawTableReader to use buffered bulk I/O so that large table products with millions of records can be validated without extreme performance degradation | |:yellow_circle:| | p.should-have             |
+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                                                                     | I&T Status        | Priority / Bug Severity   |
+===========================================================================================================================================================================================================+===================+===========================+
| `pds4-jparser#197`_ As a PDS data engineer, I want RawTableReader to use buffered bulk I/O so that large table products with millions of records can be validated without extreme performance degradation | |:yellow_circle:| | p.should-have             |
+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Portal-ds-view
~~~~~~~~~~~~~~
*Data Set View application (pds.nasa.gov/ds-view)*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/portal-ds-view#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/portal-ds-view>`_
     - `Issue Tracking <https://github.com/NASA-PDS/portal-ds-view/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/portal-ds-view/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/portal-ds-view/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/portal-ds-view/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                             | I&T Status      | Priority / Bug Severity   |
+===================================================================================================================+=================+===========================+
| `portal-ds-view#68`_ LID with new VID still attached to old DOI                                                   | |:blue_circle:| | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `portal-ds-view#65`_ Tomcat ThreadLocal memory leak on undeploy caused by Http2SolrClient Jetty byte buffer pools | |:blue_circle:| | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Component: Peppi
----------------
*Planetary Data Explorer Python (PEPPi) client library*

--------

Peppi
~~~~~
*Planetary Data Explorer: Python (PEPPi) client library (pds.peppi) to access Planetary Data from the NASA Planetary Data System*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/peppi>`_
     - `Github Repo <https://github.com/NASA-PDS/peppi>`_
     - `Issue Tracking <https://github.com/NASA-PDS/peppi/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/peppi/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/peppi/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/peppi/releases>`_ 


Planned Updates
+++++++++++++++
`peppi#171`_ Support DOI Search
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                             | I&T Status        | Level       | Priority / Bug Severity   |
+===================================================================+===================+=============+===========================+
| `peppi#158`_ As a data user, I want to search for products by DOI | |:yellow_circle:| | requirement | unknown                   |
+-------------------------------------------------------------------+-------------------+-------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------+-----------------+---------------------------+
| Issue                                                    | I&T Status      | Priority / Bug Severity   |
+==========================================================+=================+===========================+
| `peppi#168`_ count() does not return the total hit count | |:blue_circle:| | s.medium                  |
+----------------------------------------------------------+-----------------+---------------------------+

--------

Component: Registry Tools
-------------------------
*PDS Registry backend services and data loading tools*

--------

Harvest
~~~~~~~
*Version<=4 of the standalone Harvest client application providing the functionality for capturing and indexing product metadata into the PDS Registry system. Version 5+ are now managed through https://github.com/NASA-PDS/registry-loader/*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/registry>`_
     - `Github Repo <https://github.com/NASA-PDS/harvest>`_
     - `Issue Tracking <https://github.com/NASA-PDS/harvest/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/harvest/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/harvest/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/harvest/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+--------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                            | I&T Status        | Priority / Bug Severity   |
+==================================================================================================+===================+===========================+
| `harvest#316`_ ops:Harvest_Meta fields missing data type definitions in registry data dictionary | |:yellow_circle:| | s.critical                |
+--------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
`registry#266`_ Implement design for alternate data file paths / file path updates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry#371`_ Adapt Harvest to Support Using Inventories for Data File Metadata
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry#432`_ Onboard IPDA Partner: ISRO
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry#498`_ B18 Registry Support: High Priority Enhancements / Bug Fixes / Tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| Issue                                                                                                  | I&T Status      | Level       | Priority / Bug Severity   |
+========================================================================================================+=================+=============+===========================+
| `registry#497`_ As a developer, I want human-readable Postman collection docs auto-generated on update | |:blue_circle:| | requirement | p.should-have             |
+--------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `registry#509`_ set-archive-status does not apply to secondary products in a collection                | |:blue_circle:| | bug         | s.medium                  |
+--------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `registry#536`_ Operations team cannot access OpenSearch from staging EC2 to update context products   | |:blue_circle:| | bug         | s.critical                |
+--------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+


Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                           | I&T Status        | Priority / Bug Severity   |
+=================================================================================================================================================+===================+===========================+
| `registry#510`_ As a registry operator, I want burnup charts and per-node tracking in status reports to monitor data loading progress over time | |:yellow_circle:| | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry#543`_ As a PDS System Admin, I want to have distinct AWS security groups for the ECS service and the load balancer                    | |:green_circle:|  | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                           | I&T Status        | Priority / Bug Severity   |
+=================================================================================================================================================+===================+===========================+
| `registry#510`_ As a registry operator, I want burnup charts and per-node tracking in status reports to monitor data loading progress over time | |:yellow_circle:| | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
`registry-api#715`_ Complete Design for Supporting Registration and Search of Mirrored Archives
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry-api#617`_ Develop Test Suite for Testing Production Registry API
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry-api#682`_ Enable Free-Text Search for the PDS Registry
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry-api#698`_ Refactor Registry API Functionality for `/products/{identifier}/members/members`
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry-api#708`_ Develop a Throttling and Scaling Strategy for Registry and API
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                              | I&T Status      | Priority / Bug Severity   |
+====================================================================================+=================+===========================+
| `registry-api#708`_ Develop a Throttling and Scaling Strategy for Registry and API | |:blue_circle:| | unknown                   |
+------------------------------------------------------------------------------------+-----------------+---------------------------+


`registry-api#729`_ Update Functionality To Find When Class / Attribute Has Been Used / Exists
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| Issue                                                                                  | I&T Status      | Level       | Priority / Bug Severity   |
+========================================================================================+=================+=============+===========================+
| `registry-api#727`_ As a user, I want the exists operator to be prepended to the query | |:blue_circle:| | enhancement | p.should-have             |
+----------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+


`registry-api#749`_ B18 Registry API Support: High Priority Enhancements / Bug Fixes / Tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| Issue                                                                                                                          | I&T Status       | Level       | Priority / Bug Severity   |
+================================================================================================================================+==================+=============+===========================+
| `registry-api#717`_ Inconsistent membership support for bundles -> collections, collections -> members                         | |:green_circle:| | bug         | s.high                    |
+--------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `registry-api#791`_ As a data user, I want documentation on how XML attributes are represented across PDS API response formats | |:green_circle:| | requirement | p.should-have             |
+--------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+


`registry-api#751`_ Finalize Release of`/members` Enhancements to Production
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry-api#760`_ Automate Integration Testing in GitHub Actions CI Pipeline
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| Issue                                                                                                         | I&T Status      | Level       | Priority / Bug Severity   |
+===============================================================================================================+=================+=============+===========================+
| `registry-api#759`_ As a developer, I want to run the integration tests locally and have github actions do it | |:blue_circle:| | requirement | p.must-have               |
+---------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+


`registry-api#768`_ Complete Transition to Full Structured XML Metadata in Registry
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+-----------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                                                   | I&T Status       | Priority / Bug Severity   |
+=========================================================================================================================================+==================+===========================+
| `registry-api#788`_ Products endpoint returns multiple versions of the same LID in a single query                                       | |:green_circle:| | s.high                    |
+-----------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `registry-api#744`_ Unstable build does not complete on develop branch due to GitHub Actions runner timeout                             | |:blue_circle:|  | s.medium                  |
+-----------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `registry-api#742`_ A query to pds.nasa.gov does not respond the same as a query to pds.mcp.nasa.gov                                    | |:blue_circle:|  | s.medium                  |
+-----------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `registry-api#748`_ Investigate and fix skipped `product/{id}/member*` integration tests                                                | |:blue_circle:|  | s.medium                  |
+-----------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `registry-api#745`_ Integration tests in unstable build suite do not pass when run locally                                              | |:blue_circle:|  | s.medium                  |
+-----------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| `registry-api#829`_ Collection /members endpoint does not return complete member count for `mars2020_navcam_ops_stereo:data` collection | |:green_circle:| | s.high                    |
+-----------------------------------------------------------------------------------------------------------------------------------------+------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                       | I&T Status       | Priority / Bug Severity   |
+=============================================================================================================+==================+===========================+
| `registry-api#611`_ As a user, I want to search by a full/unique hierarchical path for a specific attribute | |:green_circle:| | p.must-have               |
+-------------------------------------------------------------------------------------------------------------+------------------+---------------------------+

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
`registry-legacy-solr#162`_ Load IPDA Partner Agency Bundles, Collections, and Context Products into Legacy Registry
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| Issue                                                                                             | I&T Status       | Level       | Priority / Bug Severity   |
+===================================================================================================+==================+=============+===========================+
| `registry-legacy-solr#135`_ As a user, I want to sync ESA PSA products from the Search API        | |:green_circle:| | requirement | p.must-have               |
+---------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `registry-legacy-solr#275`_ `pds_sync_api.py` often errors with a code 429                        | |:blue_circle:|  | bug         | s.medium                  |
+---------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `registry-legacy-solr#276`_ As an EN operator, I want the ESA PSA sync to happen automatically    | |:blue_circle:|  | requirement | p.should-have             |
+---------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `registry-legacy-solr#277`_ As a EN operator, I want to be able to exclude download of NASA files | |:green_circle:| | requirement | p.could-have              |
+---------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+


`registry-legacy-solr#244`_ B18 Registry Legacy Support: High Priority Enhancements / Bug Fixes / Tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                   | I&T Status      | Priority / Bug Severity   |
+=========================================================================================================+=================+===========================+
| `registry-legacy-solr#244`_ B18 Registry Legacy Support: High Priority Enhancements / Bug Fixes / Tasks | |:blue_circle:| | unknown                   |
+---------------------------------------------------------------------------------------------------------+-----------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+-----------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                           | I&T Status      | Priority / Bug Severity   |
+=================================================================================================================+=================+===========================+
| `registry-legacy-solr#286`_ ESA PSA sync missing collections for urn:esa:psa:em16_tgo_cas (and possibly others) | |:blue_circle:| | s.medium                  |
+-----------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                         | I&T Status       | Priority / Bug Severity   |
+===============================================================================================================+==================+===========================+
| `registry-legacy-solr#281`_ As a EN Operator, I want to automate Registry load on Harvest's Solr doc creation | |:green_circle:| | p.should-have             |
+---------------------------------------------------------------------------------------------------------------+------------------+---------------------------+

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
`registry-loader#67`_ Enforce strict schema and data type resolution during product loading
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                                                                                                                                              | I&T Status        | Level       | Priority / Bug Severity   |
+====================================================================================================================================================================================+===================+=============+===========================+
| `registry-loader#65`_ As a node operator, I want harvest to fail product loading when a namespace schema or attribute data type cannot be found                                    | |:yellow_circle:| | requirement | p.must-have               |
+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `registry-loader#66`_ As a node operator, I want to force-load products when namespace schema or attribute type is unresolvable, knowing affected fields will not be fully indexed | |:yellow_circle:| | requirement | p.must-have               |
+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+


`registry-loader#125`_ Standardize and harden logging across registry-loader
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                                                                                                                                             | I&T Status        | Level       | Priority / Bug Severity   |
+===================================================================================================================================================================================+===================+=============+===========================+
| `registry-loader#126`_ As a registry operator, I want per-product outcome logging (SUCCESS / FAILED / SKIPPED) so I can determine what happened to any specific product by LIDVID | |:yellow_circle:| | requirement | unknown                   |
+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+


`registry-loader#138`_ Establish self-contained integration test suite for registry-loader
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                      | I&T Status      | Priority / Bug Severity   |
+============================================================================================+=================+===========================+
| `registry-loader#138`_ Establish self-contained integration test suite for registry-loader | |:blue_circle:| | p.must-have               |
+--------------------------------------------------------------------------------------------+-----------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                     | I&T Status        | Priority / Bug Severity   |
+===========================================================================================================================================+===================+===========================+
| `registry-loader#87`_ Incomplete LDD load permanently blocked by stale sentinel record in data dictionary index                           | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#86`_ Harvest fails when PDS4 label contains empty class definitions                                                      | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#80`_ LDD JSON parser fails to resolve field data types across IM versions due to format changes                          | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#77`_ Harvest does not download LDD on Windows: temp file creation fails with 'The system cannot find the path specified' | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#85`_ harvest 5.1.2 is failing where harvest 5.00 works                                                                   | |:yellow_circle:| | s.critical                |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#89`_ Detect and remove stale LDD sentinel records across all node registry indexes                                       | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#105`_ Harvest cannot find datatypes for pds namespace                                                                    | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#124`_ PDS4_PDS_1J00.JSON error "Failed to download or load LDD for namespace 'pds'"                                      | |:blue_circle:|   | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#144`_ `Unexpected error (should not have made it here) while getting index sbnumd-registry`                              | |:blue_circle:|   | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#88`_ LDD fields silently not loaded when PDS4 LDD JSON uses older tooling-generated association format                   | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#160`_ PDS4_PDS_1K00 is not found                                                                                         | |:blue_circle:|   | s.low                     |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#142`_ Harvest does not create LDD download temp files on Windows, causing all products in a bundle to fail               | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#151`_ Harvest does not fail when files fail to process                                                                   | |:yellow_circle:| | unknown                   |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#154`_ LDD Error when labels are loaded at PPI                                                                            | |:blue_circle:|   | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#153`_ Harvest does not authenticate ATM user successfully with new gateway using Cognito credentials                     | |:blue_circle:|   | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#147`_ Harvest summary log per-product-type counts do not match actual success counts                                     | |:blue_circle:|   | s.medium                  |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#122`_ LDD_Info sentinel written for partial load blocks future re-download of missing fields                             | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-loader#81`_ AOSS propagation race: LDD re-downloaded and fields fail to resolve immediately after bulk load into -dd index      | |:yellow_circle:| | s.high                    |
+-------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                  | I&T Status      | Priority / Bug Severity   |
+========================================================================================================+=================+===========================+
| `registry-loader#157`_ As a registry user/operator, I want harvest to be robust to incomplete LDD load | |:blue_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Registry-mgr
~~~~~~~~~~~~
*Version<=5 of the standalone Registry Manager application responsible for managing the PDS Registry (https://github.com/NASA-PDS/registry) schemas and indexes. Version 6+ is now managed through https://github.com/NASA-PDS/registry-loader/ .*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/registry>`_
     - `Github Repo <https://github.com/NASA-PDS/registry-mgr>`_
     - `Issue Tracking <https://github.com/NASA-PDS/registry-mgr/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/registry-mgr/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/registry-mgr/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/registry-mgr/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+----------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                            | I&T Status      | Priority / Bug Severity   |
+==================================================================================+=================+===========================+
| `registry-mgr#72`_ When delete-data command is used, log file specified is empty | |:blue_circle:| | s.medium                  |
+----------------------------------------------------------------------------------+-----------------+---------------------------+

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
`registry-sweepers#201`_ Implement Handling of Partial Collections Uploads and Orphan Products
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| Issue                                                                                                    | I&T Status      | Level       | Priority / Bug Severity   |
+==========================================================================================================+=================+=============+===========================+
| `registry-sweepers#200`_ (re)implement handling of partially-uploaded collections, missing products, etc | |:blue_circle:| | enhancement | p.must-have               |
+----------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+


`registry-sweepers#205`_ Implement Support for Superseded Data using PROV LDD
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`registry-sweepers#210`_ Implement Sweepers Execution in Airflow
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                                                                                                              | I&T Status        | Level       | Priority / Bug Severity   |
+====================================================================================================================================================+===================+=============+===========================+
| `registry-sweepers#203`_ As a registry administrator, I want the system to enforce that only one sweeper can operate on a single node concurrently | |:yellow_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `registry-sweepers#208`_ legacy-sync sweeper does not run in DEV venue on EN node via airflow.                                                     | |:blue_circle:|   | bug         | s.medium                  |
+----------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+


`registry-sweepers#227`_ On-Demand Sweeper Execution Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                                                                             | I&T Status        | Level       | Priority / Bug Severity   |
+===================================================================================================================+===================+=============+===========================+
| `registry-sweepers#228`_ As a node operator, I want to run any individual sweeper by name from the command line   | |:yellow_circle:| | requirement | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `registry-sweepers#229`_ As a node operator, I want `pds-registry-sweepers` available as an installed CLI command | |:yellow_circle:| | requirement | p.should-have             |
+-------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+


`registry-sweepers#234`_ Registry Membership Completeness Flag for Bundle and Collection Products
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

Other Updates
+++++++++++++
Bugs
^^^^

+--------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                | I&T Status        | Priority / Bug Severity   |
+======================================================================================================================================+===================+===========================+
| `registry-sweepers#220`_ Race condition exists when sweepers ensures index mappings and writes document updates very soon after      | |:blue_circle:|   | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-sweepers#260`_ Missing ancestry_version = 7 for ATM registry products                                                      | |:yellow_circle:| | s.critical                |
+--------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `registry-sweepers#212`_ Legacy registry sync node assignment does not use registry API metadata, causing incorrect node assignments | |:blue_circle:|   | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                   | I&T Status        | Priority / Bug Severity   |
+=========================================================================================================================+===================+===========================+
| `registry-sweepers#211`_ As a PDS cloud operator, I want to automatically deploy sweepers with specific docker commands | |:yellow_circle:| | p.must-have               |
+-------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

Component: Search API
---------------------
*PDS Search API and client libraries*

--------

Search-api-notebook
~~~~~~~~~~~~~~~~~~~
*Jupyter notebooks for demonstrating and utilizing the Planetary Data System (PDS) Search API*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/search-api-notebook#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/search-api-notebook>`_
     - `Issue Tracking <https://github.com/NASA-PDS/search-api-notebook/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/search-api-notebook/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/search-api-notebook/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/search-api-notebook/releases>`_ 


Planned Updates
+++++++++++++++
`search-api-notebook#89`_ Improve notebook self-containment and accessibility for new users
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                       | I&T Status      | Priority / Bug Severity   |
+=============================================================================================+=================+===========================+
| `search-api-notebook#89`_ Improve notebook self-containment and accessibility for new users | |:blue_circle:| | unknown                   |
+---------------------------------------------------------------------------------------------+-----------------+---------------------------+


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

+----------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                        | I&T Status      | Priority / Bug Severity   |
+==============================================================================================+=================+===========================+
| `lasso-issues#71`_ Some TestRail cases are not translating the Acceptance Criteria correctly | |:blue_circle:| | p.must-have               |
+----------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `lasso-issues#59`_ RstRddReport.py does not create TestRail cases from GitHub issues         | |:blue_circle:| | s.medium                  |
+----------------------------------------------------------------------------------------------+-----------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                      | I&T Status      | Priority / Bug Severity   |
+============================================================================================+=================+===========================+
| `lasso-issues#62`_ Activity Collector: PR collector                                        | |:blue_circle:| | unknown                   |
+--------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `lasso-issues#61`_ Activity Collector: repository discovery and issue collection           | |:blue_circle:| | unknown                   |
+--------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `lasso-issues#63`_ Activity Collector: Release/Tag collector                               | |:blue_circle:| | unknown                   |
+--------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `lasso-issues#65`_ Activity Collector: canonical activity.json export and pds-activity CLI | |:blue_circle:| | unknown                   |
+--------------------------------------------------------------------------------------------+-----------------+---------------------------+
| `lasso-issues#64`_ Activity Collector: Issue→PR→Release correlation engine                 | |:blue_circle:| | unknown                   |
+--------------------------------------------------------------------------------------------+-----------------+---------------------------+

--------

Nasa-pds.github.io
~~~~~~~~~~~~~~~~~~
*Site for https://nasa-pds.github.io and NASA PDS Wiki*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/>`_
     - `Github Repo <https://github.com/NASA-PDS/nasa-pds.github.io>`_
     - `Issue Tracking <https://github.com/NASA-PDS/nasa-pds.github.io/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/nasa-pds.github.io/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/nasa-pds.github.io/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/nasa-pds.github.io/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                       | I&T Status       | Priority / Bug Severity   |
+=============================================================================================+==================+===========================+
| `nasa-pds.github.io#85`_ As PDS EN Ops, I want to add I&T reports that won't be overwritten | |:green_circle:| | unknown                   |
+---------------------------------------------------------------------------------------------+------------------+---------------------------+

--------

Pdsen-corral
~~~~~~~~~~~~
*umbrella project to manage the build cycle (continuous integration and stable release) for the PDS EN tools. *

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/pdsen-corral#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/pdsen-corral>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pdsen-corral/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pdsen-corral/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pdsen-corral/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pdsen-corral/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Bugs
^^^^

+------------------------------------------------------+-----------------+---------------------------+
| Issue                                                | I&T Status      | Priority / Bug Severity   |
+======================================================+=================+===========================+
| `pdsen-corral#34`_ Workflow does not update GH pages | |:blue_circle:| | unknown                   |
+------------------------------------------------------+-----------------+---------------------------+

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
`systems-engineering#142`_ B17 Security Code Scans
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------+-----------------+---------------------------+
| Issue                                              | I&T Status      | Priority / Bug Severity   |
+====================================================+=================+===========================+
| `systems-engineering#142`_ B17 Security Code Scans | |:blue_circle:| | unknown                   |
+----------------------------------------------------+-----------------+---------------------------+


`systems-engineering#143`_ B17 Prep for I&T
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------+-----------------+---------------------------+
| Issue                                       | I&T Status      | Priority / Bug Severity   |
+=============================================+=================+===========================+
| `systems-engineering#143`_ B17 Prep for I&T | |:blue_circle:| | unknown                   |
+---------------------------------------------+-----------------+---------------------------+


`systems-engineering#156`_ B17 Triage Security Code Scans
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------+-----------------+---------------------------+
| Issue                                                     | I&T Status      | Priority / Bug Severity   |
+===========================================================+=================+===========================+
| `systems-engineering#156`_ B17 Triage Security Code Scans | |:blue_circle:| | unknown                   |
+-----------------------------------------------------------+-----------------+---------------------------+


`systems-engineering#158`_ B18 Release Planning
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------+-----------------+---------------------------+
| Issue                                           | I&T Status      | Priority / Bug Severity   |
+=================================================+=================+===========================+
| `systems-engineering#158`_ B18 Release Planning | |:blue_circle:| | unknown                   |
+-------------------------------------------------+-----------------+---------------------------+


`systems-engineering#159`_ B18 Triage Security Code Scans
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------+-----------------+---------------------------+
| Issue                                                     | I&T Status      | Priority / Bug Severity   |
+===========================================================+=================+===========================+
| `systems-engineering#159`_ B18 Triage Security Code Scans | |:blue_circle:| | unknown                   |
+-----------------------------------------------------------+-----------------+---------------------------+


`systems-engineering#161`_ PDS Engineering Node Status Reporting Pipeline
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                     | I&T Status        | Priority / Bug Severity   |
+===========================================================================+===================+===========================+
| `systems-engineering#161`_ PDS Engineering Node Status Reporting Pipeline | |:yellow_circle:| | p.should-have             |
+---------------------------------------------------------------------------+-------------------+---------------------------+


--------

Component: System Tools
-----------------------
*System-level utilities and libraries*

--------

Pds-agent-skills
~~~~~~~~~~~~~~~~
*Claude Code skills marketplace for NASA PDS workflows - automated release notes, program status reports, and more*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://nasa-pds.github.io/pds-agent-skills/>`_
     - `Github Repo <https://github.com/NASA-PDS/pds-agent-skills>`_
     - `Issue Tracking <https://github.com/NASA-PDS/pds-agent-skills/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/pds-agent-skills/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/pds-agent-skills/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/pds-agent-skills/releases>`_ 


Planned Updates
+++++++++++++++
No planned updates realized for this build in this repository.

Other Updates
+++++++++++++
Requirements
^^^^^^^^^^^^

+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                                                    | I&T Status        | Priority / Bug Severity   |
+==========================================================================================================================================================================================+===================+===========================+
| `pds-agent-skills#6`_ As a PDS developer, I want to export and triage GitHub Dependabot alerts so that I can track and remediate dependency vulnerabilities across NASA-PDS repositories | |:yellow_circle:| | p.should-have             |
+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                       | I&T Status      | Priority / Bug Severity   |
+=============================================================================================================+=================+===========================+
| `pds-agent-skills#23`_ Accomplishment Synthesis Skill: transform activity.json into canonical status report | |:blue_circle:| | unknown                   |
+-------------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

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
`validate#1549`_ B18 Validate Support: High Priority Enhancements / Bug Fixes / Tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+
| Issue                                                                                                                    | I&T Status        | Level   | Priority / Bug Severity   |
+==========================================================================================================================+===================+=========+===========================+
| `validate#1265`_ Context reference check is not collapsing whitespace                                                    | |:yellow_circle:| | bug     | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+
| `validate#1635`_ Throws an error processing M4A/AAC files                                                                | |:yellow_circle:| | bug     | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+
| `validate#1632`_ Unexpected context_ref_mismatch warnings                                                                | |:yellow_circle:| | bug     | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+
| `validate#1660`_ missing_constant treated as if part of min/max in ascii table                                           | |:yellow_circle:| | bug     | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+
| `validate#1621`_ Bug: ValidationTarget.cachedTargets is public static mutable HashMap with unsynchronized check-then-act | |:yellow_circle:| | bug     | s.low                     |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+
| `validate#1684`_ ValidationTarget cache key ignores source and type parameters, causing incorrect cache hits             | |:yellow_circle:| | bug     | s.low                     |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+
| `validate#1687`_ validate does not exit non-zero when it finds no products (error.execution.no_products_found)           | |:yellow_circle:| | bug     | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------+---------------------------+


`validate#1595`_ Performance Improvements for Large Bundle Validation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                                                                                                                                                  | I&T Status        | Level       | Priority / Bug Severity   |
+========================================================================================================================================================================================+===================+=============+===========================+
| `validate#1570`_ As a PDS developer, I want inline regex patterns in FieldValueValidator pre-compiled as static constants so that per-field Pattern compilation overhead is eliminated | |:blue_circle:|   | requirement | p.should-have             |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `validate#1571`_ validate does not complete validation of large bundles (23000+ products) due to OutOfMemoryError in InMemoryRegistrar                                                 | |:yellow_circle:| | bug         | s.medium                  |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `validate#1565`_ As a PDS data engineer, I want schematron transformers to be cached rather than recompiled for every label so that bundle validation is significantly faster          | |:blue_circle:|   | requirement | p.should-have             |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `validate#1568`_ As a PDS data engineer, I want parsed DOM trees cached and reused during referential integrity checks so that labels are not re-parsed from disk a second time        | |:yellow_circle:| | enhancement | p.should-have             |
+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                    | I&T Status        | Priority / Bug Severity   |
+==========================================================================================================================+===================+===========================+
| `validate#1656`_ validate WARNs if value is below valid_minimum but equals missing_constant                              | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1657`_ validate -u fails: `ERROR [error.connection.registry] Error connecting to Registry`                     | |:green_circle:|  | s.high                    |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1662`_ PDF/A validation reports internal_error instead of not_pdfa_compliant after veraPDF upgrade to 1.30.x   | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1601`_ warning.integrity.member_not_found should be an ERROR by default, with new flag to downgrade to warning | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `validate#1548`_ validate does not fail or report errors when an explicitly-specified target file does not exist         | |:yellow_circle:| | s.medium                  |
+--------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
`EdWG#28`_ Develop Service and Tools Context Products
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------------+-----------------+---------------------------+
| Issue                                                 | I&T Status      | Priority / Bug Severity   |
+=======================================================+=================+===========================+
| `EdWG#28`_ Develop Service and Tools Context Products | |:blue_circle:| | p.could-have              |
+-------------------------------------------------------+-----------------+---------------------------+


`EdWG#53`_ Phase 1: PDS Website Page Content Migration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------+-----------------+---------------------------+
| Issue                                                  | I&T Status      | Priority / Bug Severity   |
+========================================================+=================+===========================+
| `EdWG#53`_ Phase 1: PDS Website Page Content Migration | |:blue_circle:| | unknown                   |
+--------------------------------------------------------+-----------------+---------------------------+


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
`portal#143`_ B18 Website Support: High Priority Enhancements / Bug Fixes / Tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------+-----------------+---------+---------------------------+
| Issue                                                                            | I&T Status      | Level   | Priority / Bug Severity   |
+==================================================================================+=================+=========+===========================+
| `portal#144`_ Citing page does not link to correct PDS DOI policy document       | |:blue_circle:| | bug     | s.medium                  |
+----------------------------------------------------------------------------------+-----------------+---------+---------------------------+
| `portal#145`_ Feedback widget does not direct users to pds-operator@jpl.nasa.gov | |:blue_circle:| | bug     | s.medium                  |
+----------------------------------------------------------------------------------+-----------------+---------+---------------------------+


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
`portal-drupal#108`_ Create "Data Releases" Portal
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`portal-drupal#123`_ Context Product Data Tabs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    No closed sub-issues identified for this theme in the current build yet. Click on the link in this section title for
    details.

`portal-drupal#8`_ Update Drupal Configuration for Prod Deployment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| Issue                                                                                                                            | I&T Status       | Level       | Priority / Bug Severity   |
+==================================================================================================================================+==================+=============+===========================+
| `portal-drupal#9`_ As a PDS Engineer, I need a Drupal config split configuration that supports deployments for the PDS website   | |:blue_circle:|  | requirement | unknown                   |
+----------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `portal-drupal#10`_ As a PDS Engineer, I need to update the crazyegg configuration so that it is not enabled for PDS deployments | |:blue_circle:|  | requirement | unknown                   |
+----------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+
| `portal-drupal#22`_ As a PDS Manager, I want to track web portal metrics                                                         | |:green_circle:| | requirement | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------+------------------+-------------+---------------------------+


`portal-drupal#11`_ Migrate PDS Drupal Modules from `portal-wst-docker-drupal`
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| Issue                                                                                                                          | I&T Status      | Level       | Priority / Bug Severity   |
+================================================================================================================================+=================+=============+===========================+
| `portal-drupal#13`_ As a PDS Engineer, I need to migrate the `pds_dynamic_pages` Drupal module from `portal-wst-docker-drupal` | |:blue_circle:| | requirement | p.must-have               |
+--------------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+


`portal-drupal#38`_ Launch Beta Site v2.0
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| Issue                                                                                                                     | I&T Status      | Level       | Priority / Bug Severity   |
+===========================================================================================================================+=================+=============+===========================+
| `portal-drupal#85`_ "Submitting Data to the PDS" content region is not rendering correctly in Firefox                     | |:blue_circle:| | bug         | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `portal-drupal#86`_ Searching from the custom home page search module does not redirect to search page and perform search | |:blue_circle:| | bug         | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+
| `portal-drupal#88`_ As a user, I want the home page search module to be easy to interact with on smaller viewports        | |:blue_circle:| | requirement | p.must-have               |
+---------------------------------------------------------------------------------------------------------------------------+-----------------+-------------+---------------------------+


`portal-drupal#112`_ Add initial hero imagery to site
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------------------------------------+-----------------+---------------------------+
| Issue                                                 | I&T Status      | Priority / Bug Severity   |
+=======================================================+=================+===========================+
| `portal-drupal#112`_ Add initial hero imagery to site | |:blue_circle:| | p.must-have               |
+-------------------------------------------------------+-----------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+-------------------------------------------------------------------------------------------------------+-----------------+---------------------------+
| Issue                                                                                                 | I&T Status      | Priority / Bug Severity   |
+=======================================================================================================+=================+===========================+
| `portal-drupal#129`_ Specific Bundles are generating a Drupal Error when their detail page is visited | |:blue_circle:| | p.must-have               |
+-------------------------------------------------------------------------------------------------------+-----------------+---------------------------+

Requirements
^^^^^^^^^^^^

+-------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                       | I&T Status        | Priority / Bug Severity   |
+=============================================================================================================+===================+===========================+
| `portal-drupal#16`_ As a PDS Engineer, I want to update our CRON services that synchronize context products | |:yellow_circle:| | p.must-have               |
+-------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `portal-drupal#24`_ As a portal user, I want to be able to contact someone that manages the portal website  | |:green_circle:|  | unknown                   |
+-------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
`portal-infra#132`_ Phase 2: Deploy Drupal Portal to Prod
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------+-----------------+---------+---------------------------+
| Issue                                                                        | I&T Status      | Level   | Priority / Bug Severity   |
+==============================================================================+=================+=========+===========================+
| `portal-infra#131`_ Cannot deploy unmodified WST to an EC2 with FIPS mode on | |:blue_circle:| | bug     | s.high                    |
+------------------------------------------------------------------------------+-----------------+---------+---------------------------+


`portal-infra#169`_ Improve Network Security using VPCs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+---------------------------------------------------------+-----------------+---------------------------+
| Issue                                                   | I&T Status      | Priority / Bug Severity   |
+=========================================================+=================+===========================+
| `portal-infra#169`_ Improve Network Security using VPCs | |:blue_circle:| | unknown                   |
+---------------------------------------------------------+-----------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+---------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                         | I&T Status        | Priority / Bug Severity   |
+===============================================================+===================+===========================+
| `portal-infra#145`_ Demo site gives CloudFront HTTP 502 error | |:yellow_circle:| | unknown                   |
+---------------------------------------------------------------+-------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                                        | I&T Status        | Priority / Bug Severity   |
+==============================================================================================================================================================+===================+===========================+
| `portal-infra#162`_ As a DevOps operator, I want application database data to persist independently of the application and underlying compute infrastructure | |:yellow_circle:| | unknown                   |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

Enhancements
^^^^^^^^^^^^

+--------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                | I&T Status        | Priority / Bug Severity   |
+======================================================================================+===================+===========================+
| `portal-infra#150`_ As a PDS Engineer, I want to publish the portal's ALB DNS to SSM | |:yellow_circle:| | p.must-have               |
+--------------------------------------------------------------------------------------+-------------------+---------------------------+

--------

S3-browser-cloudfront
~~~~~~~~~~~~~~~~~~~~~
*Web view for files in S3 buckets*

.. list-table:: 
   :widths: 15 15 15 15 15 15

   * - `User Guide <https://github.com/NASA-PDS/s3-browser-cloudfront#readme>`_
     - `Github Repo <https://github.com/NASA-PDS/s3-browser-cloudfront>`_
     - `Issue Tracking <https://github.com/NASA-PDS/s3-browser-cloudfront/issues>`_ 
     - `Requirements <https://github.com/NASA-PDS/s3-browser-cloudfront/tree/main/docs/requirements>`_ 
     - `Stable Release <https://github.com/NASA-PDS/s3-browser-cloudfront/releases/latest>`_ 
     - `Dev Release <https://github.com/NASA-PDS/s3-browser-cloudfront/releases>`_ 


Planned Updates
+++++++++++++++
`s3-browser-cloudfront#138`_ S3 Browser Testing and Enhancements to Support LROC Launch
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| Issue                                                                                                      | I&T Status        | Level       | Priority / Bug Severity   |
+============================================================================================================+===================+=============+===========================+
| `s3-browser-cloudfront#139`_ As an end user, I want to be able to browse LROC data in S3 bucket            | |:green_circle:|  | requirement | p.must-have               |
+------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `s3-browser-cloudfront#144`_ open-data-registry configuration broken by CloudFront PR changes              | |:yellow_circle:| | bug         | p.must-have               |
+------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+
| `s3-browser-cloudfront#178`_ S3 listing pagination enters infinite loop in directories with >1,000 objects | |:green_circle:|  | bug         | s.critical                |
+------------------------------------------------------------------------------------------------------------+-------------------+-------------+---------------------------+


Other Updates
+++++++++++++
Bugs
^^^^

+-----------------------------------------------------------------------------------------------------------------+------------------+---------------------------+
| Issue                                                                                                           | I&T Status       | Priority / Bug Severity   |
+=================================================================================================================+==================+===========================+
| `s3-browser-cloudfront#184`_ Footer contact links are not displaying correct NASA Official name or mailto links | |:green_circle:| | s.medium                  |
+-----------------------------------------------------------------------------------------------------------------+------------------+---------------------------+

Requirements
^^^^^^^^^^^^

+----------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| Issue                                                                                                                                        | I&T Status        | Priority / Bug Severity   |
+==============================================================================================================================================+===================+===========================+
| `s3-browser-cloudfront#174`_ As a PDS Engineer, I want the domain of data paths for buckets we control to be automatically configured        | |:yellow_circle:| | unknown                   |
+----------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `s3-browser-cloudfront#158`_ As a developer, I need the ability to deep link into a bucket that is served via CloudFront                     | |:green_circle:|  | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `s3-browser-cloudfront#143`_ As a developer, I want the S3 browser to work with CloudFront as the S3 passthrough vs. direct S3 bucket access | |:yellow_circle:| | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+
| `s3-browser-cloudfront#159`_ As a user, I need s3-browser to properly display breadcrumbs that include the bucket I chose                    | |:green_circle:|  | p.must-have               |
+----------------------------------------------------------------------------------------------------------------------------------------------+-------------------+---------------------------+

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
| **Cloud Operations**           | 12     | 2              | 0              | 0       | 7        | 21      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Cloud Platform Engineering** | 3      | 3              | 6              | 0       | 19       | 31      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Data Upload Manager**        | 8      | 1              | 2              | 0       | 1        | 12      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Deep Archive**               | 1      | 0              | 0              | 0       | 0        | 1       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Devops**                     | 1      | 0              | 2              | 0       | 1        | 4       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Integration And Testing**    | 0      | 0              | 0              | 0       | 12       | 12      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Nucleus**                    | 1      | 0              | 0              | 0       | 8        | 9       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Observability**              | 0      | 1              | 3              | 0       | 3        | 7       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Operations**                 | 0      | 0              | 3              | 0       | 0        | 3       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **PDS4 Information Model**     | 7      | 4              | 10             | 0       | 6        | 27      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **PDS4 Viewer**                | 3      | 1              | 1              | 0       | 0        | 5       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Peppi**                      | 1      | 0              | 1              | 0       | 1        | 3       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Registry Tools**             | 35     | 3              | 18             | 0       | 24       | 80      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Search API**                 | 0      | 0              | 0              | 0       | 1        | 1       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **System Engineering**         | 3      | 5              | 2              | 0       | 6        | 16      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **System Tools**               | 0      | 1              | 1              | 0       | 0        | 2       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Validate**                   | 13     | 1              | 2              | 0       | 2        | 18      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Web Content**                | 2      | 0              | 0              | 0       | 3        | 5       |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **Web Dev**                    | 8      | 1              | 13             | 0       | 9        | 31      |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+
| **TOTAL**                      | **98** | **23**         | **64**         | **0**   | **103**  | **288** |
+--------------------------------+--------+----------------+----------------+---------+----------+---------+


Liens
=====

+---------+---------+-------------+
| Issue   | Title   | Rationale   |
+=========+=========+=============+
+---------+---------+-------------+

Engineering Node Software Catalog
=================================
The Engineering Node Software resources are listed in the `Software Release Summary (B18)`_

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

.. _plan B18: https://nasa-pds.github.io/releases/18/plan.html
.. _pds4-information-model#1037: https://github.com/NASA-PDS/pds4-information-model/issues/1037
.. _pds4-information-model#1065: https://github.com/NASA-PDS/pds4-information-model/issues/1065
.. _pds4-information-model#1076: https://github.com/NASA-PDS/pds4-information-model/issues/1076
.. _pds4-information-model#1080: https://github.com/NASA-PDS/pds4-information-model/issues/1080
.. _pds4-information-model#1086: https://github.com/NASA-PDS/pds4-information-model/issues/1086
.. _pds4-information-model#1088: https://github.com/NASA-PDS/pds4-information-model/issues/1088
.. _pds4-information-model#1092: https://github.com/NASA-PDS/pds4-information-model/issues/1092
.. _pds4-information-model#1094: https://github.com/NASA-PDS/pds4-information-model/issues/1094
.. _pds4-information-model#1101: https://github.com/NASA-PDS/pds4-information-model/issues/1101
.. _pds4-information-model#1102: https://github.com/NASA-PDS/pds4-information-model/issues/1102
.. _pds4-information-model#1104: https://github.com/NASA-PDS/pds4-information-model/issues/1104
.. _cloud-ops#34: https://github.com/NASA-PDS/cloud-ops/issues/34
.. _cloud-ops#6: https://github.com/NASA-PDS/cloud-ops/issues/6
.. _cloud-ops#7: https://github.com/NASA-PDS/cloud-ops/issues/7
.. _cloud-ops#8: https://github.com/NASA-PDS/cloud-ops/issues/8
.. _cloud-ops#9: https://github.com/NASA-PDS/cloud-ops/issues/9
.. _cloud-ops#10: https://github.com/NASA-PDS/cloud-ops/issues/10
.. _cloud-ops#16: https://github.com/NASA-PDS/cloud-ops/issues/16
.. _outlaw-tracker#54: https://github.com/NASA-PDS/outlaw-tracker/issues/54
.. _outlaw-tracker#50: https://github.com/NASA-PDS/outlaw-tracker/issues/50
.. _outlaw-tracker#39: https://github.com/NASA-PDS/outlaw-tracker/issues/39
.. _outlaw-tracker#66: https://github.com/NASA-PDS/outlaw-tracker/issues/66
.. _outlaw-tracker#28: https://github.com/NASA-PDS/outlaw-tracker/issues/28
.. _outlaw-tracker#29: https://github.com/NASA-PDS/outlaw-tracker/issues/29
.. _outlaw-tracker#26: https://github.com/NASA-PDS/outlaw-tracker/issues/26
.. _outlaw-tracker#65: https://github.com/NASA-PDS/outlaw-tracker/issues/65
.. _outlaw-tracker#47: https://github.com/NASA-PDS/outlaw-tracker/issues/47
.. _outlaw-tracker#17: https://github.com/NASA-PDS/outlaw-tracker/issues/17
.. _outlaw-tracker#58: https://github.com/NASA-PDS/outlaw-tracker/issues/58
.. _outlaw-tracker#46: https://github.com/NASA-PDS/outlaw-tracker/issues/46
.. _outlaw-tracker#53: https://github.com/NASA-PDS/outlaw-tracker/issues/53
.. _outlaw-tracker#52: https://github.com/NASA-PDS/outlaw-tracker/issues/52
.. _pdc-cds-infra#18: https://github.com/NASA-PDS/pdc-cds-infra/issues/18
.. _pdc-cds-infra#81: https://github.com/NASA-PDS/pdc-cds-infra/issues/81
.. _pdc-cds-infra#129: https://github.com/NASA-PDS/pdc-cds-infra/issues/129
.. _pdc-cds-infra#78: https://github.com/NASA-PDS/pdc-cds-infra/issues/78
.. _pdc-cds-infra#47: https://github.com/NASA-PDS/pdc-cds-infra/issues/47
.. _pdc-cds-infra#130: https://github.com/NASA-PDS/pdc-cds-infra/issues/130
.. _pdc-cds-infra#48: https://github.com/NASA-PDS/pdc-cds-infra/issues/48
.. _pdc-cds-infra#43: https://github.com/NASA-PDS/pdc-cds-infra/issues/43
.. _pdc-cds-infra#67: https://github.com/NASA-PDS/pdc-cds-infra/issues/67
.. _pdc-cds-infra#44: https://github.com/NASA-PDS/pdc-cds-infra/issues/44
.. _pdc-cds-infra#111: https://github.com/NASA-PDS/pdc-cds-infra/issues/111
.. _pdc-cds-infra#121: https://github.com/NASA-PDS/pdc-cds-infra/issues/121
.. _pdc-cds-infra#67: https://github.com/NASA-PDS/pdc-cds-infra/issues/67
.. _pdc-cds-infra#136: https://github.com/NASA-PDS/pdc-cds-infra/issues/136
.. _pdc-tf-modules#41: https://github.com/NASA-PDS/pdc-tf-modules/issues/41
.. _planetary-data-cloud#157: https://github.com/NASA-PDS/planetary-data-cloud/issues/157
.. _planetary-data-cloud#166: https://github.com/NASA-PDS/planetary-data-cloud/issues/166
.. _planetary-data-cloud#179: https://github.com/NASA-PDS/planetary-data-cloud/issues/179
.. _planetary-data-cloud#195: https://github.com/NASA-PDS/planetary-data-cloud/issues/195
.. _planetary-data-cloud#200: https://github.com/NASA-PDS/planetary-data-cloud/issues/200
.. _planetary-data-cloud#205: https://github.com/NASA-PDS/planetary-data-cloud/issues/205
.. _planetary-data-cloud#207: https://github.com/NASA-PDS/planetary-data-cloud/issues/207
.. _planetary-data-cloud#216: https://github.com/NASA-PDS/planetary-data-cloud/issues/216
.. _planetary-data-cloud#220: https://github.com/NASA-PDS/planetary-data-cloud/issues/220
.. _planetary-data-cloud#222: https://github.com/NASA-PDS/planetary-data-cloud/issues/222
.. _planetary-data-cloud#227: https://github.com/NASA-PDS/planetary-data-cloud/issues/227
.. _planetary-data-cloud#233: https://github.com/NASA-PDS/planetary-data-cloud/issues/233
.. _planetary-data-cloud#234: https://github.com/NASA-PDS/planetary-data-cloud/issues/234
.. _planetary-data-cloud#235: https://github.com/NASA-PDS/planetary-data-cloud/issues/235
.. _planetary-data-cloud#249: https://github.com/NASA-PDS/planetary-data-cloud/issues/249
.. _planetary-data-cloud#284: https://github.com/NASA-PDS/planetary-data-cloud/issues/284
.. _data-upload-manager#349: https://github.com/NASA-PDS/data-upload-manager/issues/349
.. _data-upload-manager#365: https://github.com/NASA-PDS/data-upload-manager/issues/365
.. _data-upload-manager#368: https://github.com/NASA-PDS/data-upload-manager/issues/368
.. _data-upload-manager#387: https://github.com/NASA-PDS/data-upload-manager/issues/387
.. _data-upload-manager#352: https://github.com/NASA-PDS/data-upload-manager/issues/352
.. _data-upload-manager#358: https://github.com/NASA-PDS/data-upload-manager/issues/358
.. _data-upload-manager#392: https://github.com/NASA-PDS/data-upload-manager/issues/392
.. _data-upload-manager#390: https://github.com/NASA-PDS/data-upload-manager/issues/390
.. _data-upload-manager#361: https://github.com/NASA-PDS/data-upload-manager/issues/361
.. _data-upload-manager#382: https://github.com/NASA-PDS/data-upload-manager/issues/382
.. _data-upload-manager#366: https://github.com/NASA-PDS/data-upload-manager/issues/366
.. _data-upload-manager#380: https://github.com/NASA-PDS/data-upload-manager/issues/380
.. _deep-archive#255: https://github.com/NASA-PDS/deep-archive/issues/255
.. _devops#86: https://github.com/NASA-PDS/devops/issues/86
.. _roundup-action#179: https://github.com/NASA-PDS/roundup-action/issues/179
.. _roundup-action#182: https://github.com/NASA-PDS/roundup-action/issues/182
.. _roundup-action#170: https://github.com/NASA-PDS/roundup-action/issues/170
.. _system-i-n-t#76: https://github.com/NASA-PDS/system-i-n-t/issues/76
.. _system-i-n-t#77: https://github.com/NASA-PDS/system-i-n-t/issues/77
.. _system-i-n-t#78: https://github.com/NASA-PDS/system-i-n-t/issues/78
.. _system-i-n-t#79: https://github.com/NASA-PDS/system-i-n-t/issues/79
.. _system-i-n-t#80: https://github.com/NASA-PDS/system-i-n-t/issues/80
.. _system-i-n-t#81: https://github.com/NASA-PDS/system-i-n-t/issues/81
.. _system-i-n-t#82: https://github.com/NASA-PDS/system-i-n-t/issues/82
.. _system-i-n-t#83: https://github.com/NASA-PDS/system-i-n-t/issues/83
.. _system-i-n-t#84: https://github.com/NASA-PDS/system-i-n-t/issues/84
.. _system-i-n-t#85: https://github.com/NASA-PDS/system-i-n-t/issues/85
.. _system-i-n-t#86: https://github.com/NASA-PDS/system-i-n-t/issues/86
.. _system-i-n-t#87: https://github.com/NASA-PDS/system-i-n-t/issues/87
.. _nucleus#128: https://github.com/NASA-PDS/nucleus/issues/128
.. _nucleus#138: https://github.com/NASA-PDS/nucleus/issues/138
.. _nucleus#144: https://github.com/NASA-PDS/nucleus/issues/144
.. _nucleus#178: https://github.com/NASA-PDS/nucleus/issues/178
.. _nucleus#184: https://github.com/NASA-PDS/nucleus/issues/184
.. _nucleus#198: https://github.com/NASA-PDS/nucleus/issues/198
.. _nucleus#202: https://github.com/NASA-PDS/nucleus/issues/202
.. _nucleus#207: https://github.com/NASA-PDS/nucleus/issues/207
.. _nucleus#222: https://github.com/NASA-PDS/nucleus/issues/222
.. _o11y-cloudfront-batch#63: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/63
.. _o11y-cloudfront-batch#70: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/70
.. _o11y-cloudfront-batch#71: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/71
.. _o11y-cloudfront-batch#53: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/53
.. _o11y-cloudfront-batch#75: https://github.com/NASA-PDS/o11y-cloudfront-batch/issues/75
.. _o11y-platform#40: https://github.com/NASA-PDS/o11y-platform/issues/40
.. _o11y-platform#22: https://github.com/NASA-PDS/o11y-platform/issues/22
.. _en-ops-utils#19: https://github.com/NASA-PDS/en-ops-utils/issues/19
.. _en-ops-utils#18: https://github.com/NASA-PDS/en-ops-utils/issues/18
.. _en-ops-utils#16: https://github.com/NASA-PDS/en-ops-utils/issues/16
.. _pds4-context-products#85: https://github.com/NASA-PDS/pds4-context-products/issues/85
.. _pds4-context-products#84: https://github.com/NASA-PDS/pds4-context-products/issues/84
.. _pds4-context-products#94: https://github.com/NASA-PDS/pds4-context-products/issues/94
.. _pds4-information-model#1014: https://github.com/NASA-PDS/pds4-information-model/issues/1014
.. _pds4-information-model#1037: https://github.com/NASA-PDS/pds4-information-model/issues/1037
.. _pds4-information-model#1047: https://github.com/NASA-PDS/pds4-information-model/issues/1047
.. _pds4-information-model#1059: https://github.com/NASA-PDS/pds4-information-model/issues/1059
.. _pds4-information-model#1076: https://github.com/NASA-PDS/pds4-information-model/issues/1076
.. _pds4-information-model#1092: https://github.com/NASA-PDS/pds4-information-model/issues/1092
.. _pds4-information-model#1094: https://github.com/NASA-PDS/pds4-information-model/issues/1094
.. _pds4-information-model#1104: https://github.com/NASA-PDS/pds4-information-model/issues/1104
.. _pds4-information-model#1015: https://github.com/NASA-PDS/pds4-information-model/issues/1015
.. _pds4-information-model#1016: https://github.com/NASA-PDS/pds4-information-model/issues/1016
.. _pds4-information-model#1017: https://github.com/NASA-PDS/pds4-information-model/issues/1017
.. _pds4-information-model#1102: https://github.com/NASA-PDS/pds4-information-model/issues/1102
.. _pds4-information-model#1101: https://github.com/NASA-PDS/pds4-information-model/issues/1101
.. _pds4-information-model#1086: https://github.com/NASA-PDS/pds4-information-model/issues/1086
.. _pds4-information-model#1026: https://github.com/NASA-PDS/pds4-information-model/issues/1026
.. _pds4-information-model#1067: https://github.com/NASA-PDS/pds4-information-model/issues/1067
.. _pds4-information-model#1049: https://github.com/NASA-PDS/pds4-information-model/issues/1049
.. _pds4-information-model#1056: https://github.com/NASA-PDS/pds4-information-model/issues/1056
.. _pds4-information-model#1042: https://github.com/NASA-PDS/pds4-information-model/issues/1042
.. _pds4-information-model#1065: https://github.com/NASA-PDS/pds4-information-model/issues/1065
.. _pds4-information-model#1038: https://github.com/NASA-PDS/pds4-information-model/issues/1038
.. _pds4-information-model#1079: https://github.com/NASA-PDS/pds4-information-model/issues/1079
.. _pds4-information-model#1040: https://github.com/NASA-PDS/pds4-information-model/issues/1040
.. _pds4-information-model#1082: https://github.com/NASA-PDS/pds4-information-model/issues/1082
.. _pds4-jparser#200: https://github.com/NASA-PDS/pds4-jparser/issues/200
.. _pds4-jparser#197: https://github.com/NASA-PDS/pds4-jparser/issues/197
.. _pds4-jparser#197: https://github.com/NASA-PDS/pds4-jparser/issues/197
.. _portal-ds-view#68: https://github.com/NASA-PDS/portal-ds-view/issues/68
.. _portal-ds-view#65: https://github.com/NASA-PDS/portal-ds-view/issues/65
.. _peppi#171: https://github.com/NASA-PDS/peppi/issues/171
.. _peppi#158: https://github.com/NASA-PDS/peppi/issues/158
.. _peppi#168: https://github.com/NASA-PDS/peppi/issues/168
.. _harvest#316: https://github.com/NASA-PDS/harvest/issues/316
.. _registry#266: https://github.com/NASA-PDS/registry/issues/266
.. _registry#371: https://github.com/NASA-PDS/registry/issues/371
.. _registry#432: https://github.com/NASA-PDS/registry/issues/432
.. _registry#498: https://github.com/NASA-PDS/registry/issues/498
.. _registry#497: https://github.com/NASA-PDS/registry/issues/497
.. _registry#509: https://github.com/NASA-PDS/registry/issues/509
.. _registry#536: https://github.com/NASA-PDS/registry/issues/536
.. _registry#510: https://github.com/NASA-PDS/registry/issues/510
.. _registry#543: https://github.com/NASA-PDS/registry/issues/543
.. _registry#510: https://github.com/NASA-PDS/registry/issues/510
.. _registry-api#715: https://github.com/NASA-PDS/registry-api/issues/715
.. _registry-api#617: https://github.com/NASA-PDS/registry-api/issues/617
.. _registry-api#682: https://github.com/NASA-PDS/registry-api/issues/682
.. _registry-api#698: https://github.com/NASA-PDS/registry-api/issues/698
.. _registry-api#708: https://github.com/NASA-PDS/registry-api/issues/708
.. _registry-api#729: https://github.com/NASA-PDS/registry-api/issues/729
.. _registry-api#727: https://github.com/NASA-PDS/registry-api/issues/727
.. _registry-api#749: https://github.com/NASA-PDS/registry-api/issues/749
.. _registry-api#717: https://github.com/NASA-PDS/registry-api/issues/717
.. _registry-api#791: https://github.com/NASA-PDS/registry-api/issues/791
.. _registry-api#751: https://github.com/NASA-PDS/registry-api/issues/751
.. _registry-api#760: https://github.com/NASA-PDS/registry-api/issues/760
.. _registry-api#759: https://github.com/NASA-PDS/registry-api/issues/759
.. _registry-api#768: https://github.com/NASA-PDS/registry-api/issues/768
.. _registry-api#788: https://github.com/NASA-PDS/registry-api/issues/788
.. _registry-api#744: https://github.com/NASA-PDS/registry-api/issues/744
.. _registry-api#742: https://github.com/NASA-PDS/registry-api/issues/742
.. _registry-api#748: https://github.com/NASA-PDS/registry-api/issues/748
.. _registry-api#745: https://github.com/NASA-PDS/registry-api/issues/745
.. _registry-api#829: https://github.com/NASA-PDS/registry-api/issues/829
.. _registry-api#611: https://github.com/NASA-PDS/registry-api/issues/611
.. _registry-legacy-solr#162: https://github.com/NASA-PDS/registry-legacy-solr/issues/162
.. _registry-legacy-solr#135: https://github.com/NASA-PDS/registry-legacy-solr/issues/135
.. _registry-legacy-solr#275: https://github.com/NASA-PDS/registry-legacy-solr/issues/275
.. _registry-legacy-solr#276: https://github.com/NASA-PDS/registry-legacy-solr/issues/276
.. _registry-legacy-solr#277: https://github.com/NASA-PDS/registry-legacy-solr/issues/277
.. _registry-legacy-solr#244: https://github.com/NASA-PDS/registry-legacy-solr/issues/244
.. _registry-legacy-solr#286: https://github.com/NASA-PDS/registry-legacy-solr/issues/286
.. _registry-legacy-solr#281: https://github.com/NASA-PDS/registry-legacy-solr/issues/281
.. _registry-loader#67: https://github.com/NASA-PDS/registry-loader/issues/67
.. _registry-loader#65: https://github.com/NASA-PDS/registry-loader/issues/65
.. _registry-loader#66: https://github.com/NASA-PDS/registry-loader/issues/66
.. _registry-loader#125: https://github.com/NASA-PDS/registry-loader/issues/125
.. _registry-loader#126: https://github.com/NASA-PDS/registry-loader/issues/126
.. _registry-loader#138: https://github.com/NASA-PDS/registry-loader/issues/138
.. _registry-loader#87: https://github.com/NASA-PDS/registry-loader/issues/87
.. _registry-loader#86: https://github.com/NASA-PDS/registry-loader/issues/86
.. _registry-loader#80: https://github.com/NASA-PDS/registry-loader/issues/80
.. _registry-loader#77: https://github.com/NASA-PDS/registry-loader/issues/77
.. _registry-loader#85: https://github.com/NASA-PDS/registry-loader/issues/85
.. _registry-loader#89: https://github.com/NASA-PDS/registry-loader/issues/89
.. _registry-loader#105: https://github.com/NASA-PDS/registry-loader/issues/105
.. _registry-loader#124: https://github.com/NASA-PDS/registry-loader/issues/124
.. _registry-loader#144: https://github.com/NASA-PDS/registry-loader/issues/144
.. _registry-loader#88: https://github.com/NASA-PDS/registry-loader/issues/88
.. _registry-loader#160: https://github.com/NASA-PDS/registry-loader/issues/160
.. _registry-loader#142: https://github.com/NASA-PDS/registry-loader/issues/142
.. _registry-loader#151: https://github.com/NASA-PDS/registry-loader/issues/151
.. _registry-loader#154: https://github.com/NASA-PDS/registry-loader/issues/154
.. _registry-loader#153: https://github.com/NASA-PDS/registry-loader/issues/153
.. _registry-loader#147: https://github.com/NASA-PDS/registry-loader/issues/147
.. _registry-loader#122: https://github.com/NASA-PDS/registry-loader/issues/122
.. _registry-loader#81: https://github.com/NASA-PDS/registry-loader/issues/81
.. _registry-loader#157: https://github.com/NASA-PDS/registry-loader/issues/157
.. _registry-mgr#72: https://github.com/NASA-PDS/registry-mgr/issues/72
.. _registry-sweepers#201: https://github.com/NASA-PDS/registry-sweepers/issues/201
.. _registry-sweepers#200: https://github.com/NASA-PDS/registry-sweepers/issues/200
.. _registry-sweepers#205: https://github.com/NASA-PDS/registry-sweepers/issues/205
.. _registry-sweepers#210: https://github.com/NASA-PDS/registry-sweepers/issues/210
.. _registry-sweepers#203: https://github.com/NASA-PDS/registry-sweepers/issues/203
.. _registry-sweepers#208: https://github.com/NASA-PDS/registry-sweepers/issues/208
.. _registry-sweepers#227: https://github.com/NASA-PDS/registry-sweepers/issues/227
.. _registry-sweepers#228: https://github.com/NASA-PDS/registry-sweepers/issues/228
.. _registry-sweepers#229: https://github.com/NASA-PDS/registry-sweepers/issues/229
.. _registry-sweepers#234: https://github.com/NASA-PDS/registry-sweepers/issues/234
.. _registry-sweepers#220: https://github.com/NASA-PDS/registry-sweepers/issues/220
.. _registry-sweepers#260: https://github.com/NASA-PDS/registry-sweepers/issues/260
.. _registry-sweepers#212: https://github.com/NASA-PDS/registry-sweepers/issues/212
.. _registry-sweepers#211: https://github.com/NASA-PDS/registry-sweepers/issues/211
.. _search-api-notebook#89: https://github.com/NASA-PDS/search-api-notebook/issues/89
.. _.github#23: https://github.com/NASA-PDS/.github/issues/23
.. _lasso-issues#71: https://github.com/NASA-PDS/lasso-issues/issues/71
.. _lasso-issues#59: https://github.com/NASA-PDS/lasso-issues/issues/59
.. _lasso-issues#62: https://github.com/NASA-PDS/lasso-issues/issues/62
.. _lasso-issues#61: https://github.com/NASA-PDS/lasso-issues/issues/61
.. _lasso-issues#63: https://github.com/NASA-PDS/lasso-issues/issues/63
.. _lasso-issues#65: https://github.com/NASA-PDS/lasso-issues/issues/65
.. _lasso-issues#64: https://github.com/NASA-PDS/lasso-issues/issues/64
.. _nasa-pds.github.io#85: https://github.com/NASA-PDS/nasa-pds.github.io/issues/85
.. _pdsen-corral#34: https://github.com/NASA-PDS/pdsen-corral/issues/34
.. _systems-engineering#142: https://github.com/NASA-PDS/systems-engineering/issues/142
.. _systems-engineering#143: https://github.com/NASA-PDS/systems-engineering/issues/143
.. _systems-engineering#156: https://github.com/NASA-PDS/systems-engineering/issues/156
.. _systems-engineering#158: https://github.com/NASA-PDS/systems-engineering/issues/158
.. _systems-engineering#159: https://github.com/NASA-PDS/systems-engineering/issues/159
.. _systems-engineering#161: https://github.com/NASA-PDS/systems-engineering/issues/161
.. _pds-agent-skills#6: https://github.com/NASA-PDS/pds-agent-skills/issues/6
.. _pds-agent-skills#23: https://github.com/NASA-PDS/pds-agent-skills/issues/23
.. _validate#1549: https://github.com/NASA-PDS/validate/issues/1549
.. _validate#1265: https://github.com/NASA-PDS/validate/issues/1265
.. _validate#1635: https://github.com/NASA-PDS/validate/issues/1635
.. _validate#1632: https://github.com/NASA-PDS/validate/issues/1632
.. _validate#1660: https://github.com/NASA-PDS/validate/issues/1660
.. _validate#1621: https://github.com/NASA-PDS/validate/issues/1621
.. _validate#1684: https://github.com/NASA-PDS/validate/issues/1684
.. _validate#1687: https://github.com/NASA-PDS/validate/issues/1687
.. _validate#1595: https://github.com/NASA-PDS/validate/issues/1595
.. _validate#1570: https://github.com/NASA-PDS/validate/issues/1570
.. _validate#1571: https://github.com/NASA-PDS/validate/issues/1571
.. _validate#1565: https://github.com/NASA-PDS/validate/issues/1565
.. _validate#1568: https://github.com/NASA-PDS/validate/issues/1568
.. _validate#1656: https://github.com/NASA-PDS/validate/issues/1656
.. _validate#1657: https://github.com/NASA-PDS/validate/issues/1657
.. _validate#1662: https://github.com/NASA-PDS/validate/issues/1662
.. _validate#1601: https://github.com/NASA-PDS/validate/issues/1601
.. _validate#1548: https://github.com/NASA-PDS/validate/issues/1548
.. _EdWG#28: https://github.com/NASA-PDS/EdWG/issues/28
.. _EdWG#53: https://github.com/NASA-PDS/EdWG/issues/53
.. _portal#143: https://github.com/NASA-PDS/portal/issues/143
.. _portal#144: https://github.com/NASA-PDS/portal/issues/144
.. _portal#145: https://github.com/NASA-PDS/portal/issues/145
.. _portal-drupal#108: https://github.com/NASA-PDS/portal-drupal/issues/108
.. _portal-drupal#123: https://github.com/NASA-PDS/portal-drupal/issues/123
.. _portal-drupal#8: https://github.com/NASA-PDS/portal-drupal/issues/8
.. _portal-drupal#9: https://github.com/NASA-PDS/portal-drupal/issues/9
.. _portal-drupal#10: https://github.com/NASA-PDS/portal-drupal/issues/10
.. _portal-drupal#22: https://github.com/NASA-PDS/portal-drupal/issues/22
.. _portal-drupal#11: https://github.com/NASA-PDS/portal-drupal/issues/11
.. _portal-drupal#13: https://github.com/NASA-PDS/portal-drupal/issues/13
.. _portal-drupal#38: https://github.com/NASA-PDS/portal-drupal/issues/38
.. _portal-drupal#85: https://github.com/NASA-PDS/portal-drupal/issues/85
.. _portal-drupal#86: https://github.com/NASA-PDS/portal-drupal/issues/86
.. _portal-drupal#88: https://github.com/NASA-PDS/portal-drupal/issues/88
.. _portal-drupal#112: https://github.com/NASA-PDS/portal-drupal/issues/112
.. _portal-drupal#129: https://github.com/NASA-PDS/portal-drupal/issues/129
.. _portal-drupal#16: https://github.com/NASA-PDS/portal-drupal/issues/16
.. _portal-drupal#24: https://github.com/NASA-PDS/portal-drupal/issues/24
.. _portal-infra#132: https://github.com/NASA-PDS/portal-infra/issues/132
.. _portal-infra#131: https://github.com/NASA-PDS/portal-infra/issues/131
.. _portal-infra#169: https://github.com/NASA-PDS/portal-infra/issues/169
.. _portal-infra#145: https://github.com/NASA-PDS/portal-infra/issues/145
.. _portal-infra#162: https://github.com/NASA-PDS/portal-infra/issues/162
.. _portal-infra#150: https://github.com/NASA-PDS/portal-infra/issues/150
.. _s3-browser-cloudfront#138: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/138
.. _s3-browser-cloudfront#139: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/139
.. _s3-browser-cloudfront#144: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/144
.. _s3-browser-cloudfront#178: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/178
.. _s3-browser-cloudfront#184: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/184
.. _s3-browser-cloudfront#174: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/174
.. _s3-browser-cloudfront#158: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/158
.. _s3-browser-cloudfront#143: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/143
.. _s3-browser-cloudfront#159: https://github.com/NASA-PDS/s3-browser-cloudfront/issues/159
.. _Software Release Summary (B18): https://nasa-pds.github.io/releases/18/index.html
.. _PDS Standalone: https://nasa-pds.github.io/releases/11.1/index.html#standalone-tools-and-libraries
.. _PDS Discipline Nodes: https://nasa-pds.github.io/releases/11.1/index.html#discipline-node-services
.. _PDS Engineering Node Only: https://nasa-pds.github.io/releases/11.1/index.html#enineering-node-services
.. _PDS Deep Archive Software Requirements and Design Document (SRD/SDD): https://github.com/NASA-PDS/pds-deep-archive/blob/master/docs/pds4_nssdca_delivery_design_20191219.docx
.. _PDS DOI Service Requirements and Design Document (SRD/SDD): https://github.com/NASA-PDS/pds-doi-service/blob/master/docs/design/pds-doi-service-srd.md