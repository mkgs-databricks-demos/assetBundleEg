# assetBundleEg
Asset Bundle Examples
***

The purpose of this repo is to demo interesting examples of more complicated Databricks Asset Bundles at the request of Databricks customers.  Have a question for how to handle something in an Asset Bundle?  Have your Databricks account team reach out to Healthcare & Life Science's Solutions Architect Matthew Giglia for details.  

## Required Set Up

- These examples are intended to be able to run in [Databricks Free Edition](https://www.databricks.com/learn/free-edition) in addition to any other Databricks workspace.  The only limitation of Databricks Free Edition being that the size of the data used is small and the only compute available is Serverless.  If classic compute is required for an example (because the example requires some sort of complex cluster configuration as the reason for the demo) it will be noted specifically.  
- Fork this repo to preserve any required changes to run the examples in your environment. 
- All databricks.yml files contains targets for deploying to Databricks workspaces.  These are set using the `workspace host`.  Each of the host urls is set to the `mgiglia-solutions` Databricks Free Edition workspace by default.  After forking the repo, users should update each databricks.yml with their workspace host urls of choice.  
- Each target other than **prod** will have a prefix set with the target and developer's short user name just like in standard development targets.  This is intended to make it easy for running the examples in Free Edition, but users may explictly override this by setting their own workspace host urls directly in the yamls.  
- **dev** target deployments are set to use default source linked deployment, and all other targets will always assume workspace folder path of `/Workspace/${bundle.target}/.bundle/${bundle.name}`.  Before deploying to non dev targets such as "test", "uat", "staging" or "prod" in Free Edition, be sure to make these paths available by creating a `/Workspace/test/`, `/Workspace/uat/`, etc folders respectively.  Alternatively override the deployment path in the databricks.yml's target's workspace root path directly.  
- Each databricks.yml contains a variable for the Unity Catalog catalog and schemas that should be used.  Where possible the catalog's will be designated simply to match the target names to show a minimumally CI/CD driven set up of Unity Catalog.  Create these catalogs ahead of time and ensure the user or service principal has USE and CREATE SCHEMA as minimum grants.  In most cases the asset bundles themselves will create schemas, volumes, registerd models, etc to show best practices for multiple deployable resources in development envrionments.  Optionally the user name override each targets catalog but schema creation may be required at least in the development target for most Asset Bundle examples.  
- For examples using Machine Learning, a `/Workspace/experiments/` folder is also required.  
- Most examples use a Databricks workspace serivce principal for the run as user in environments other **dev** to demonstrate best practices.  Comment out these lines in each databricks.yml to return to defaults or set the run_as to a username.  Alternatively the following principals are easily created in Databricks Free Edition in the worksapce settings.  (Replace with the appropriate principal id in your databrick.yml) 
  * **sys-int-test-principal** for the test and UAT targets 
  * **prod-principal** for the production target 

> Please contact [matthew.giglia@databricks.com](mailto:matthew.giglia@databricks.com) with detailed questions if assistnace is needed.  

#### **Special Note**: 
> The purpose of this repo is for demoing Databricks functionality, and allowing users to try and learn these on their own.  No code here is intended for use in a production environment and there is no guarantee that the code will work or that it will be updated in any timely fashion should it not work as intended.  Everything here is for educational purposes only.  Users may fork the code or copy pieces of it for use in their own Databricks projects, however the developer is responsible to unit and system integration testing before using any classes or methods found here after doing so.  

***

## Bundle Examples:  

- **common-utils**:  Syncs files common utilties and config folder for use in more than one bundle outside of either bundle's root directories.  Contains two bundles: "bundle_one" is a simple workflow with a notebook task, whereas "bundle_two" contains a Spark Declarative Pipeline.  Deploy to both dev with source linked deployment and to the test target without source linked deployment to verify the demo.  