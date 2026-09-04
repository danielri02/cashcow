#!/bin/bash

# rm -rf package/app lambda_deployment.zip
# cp -r app package/

# cd package/
# zip -r ../lambda_deployment.zip . 
# cd ..

# aws s3 cp lambda_deployment.zip s3://lambdas/lambda_deployment.zip
# aws s3api put-object \
#   --bucket lambdas \
#   --key lambda_deployment.zip \
#   --body lambda_deployment.zip

# aws lambda update-function-code \
# --function-name robopulse-api-2478-6 \
# --s3-bucket lambdas \
# --s3-key lambda_deployment.zip

aws lambda update-function-code \
--function-name robopulse-api-2478-6 \
--s3-bucket rev-2478-cashcow-daniel \
--s3-key lambda_deployment.zip