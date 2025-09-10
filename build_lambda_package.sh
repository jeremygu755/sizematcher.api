#!/bin/bash

# Build Lambda deployment package with Lambda-compatible dependencies
set -e

echo "Building Lambda deployment package..."

# Create a temporary directory for building
BUILD_DIR="lambda_build"
rm -rf $BUILD_DIR
mkdir -p $BUILD_DIR

# Copy the Lambda handler code
echo "Copying Lambda handler code..."
cp -r lambda_handler/* $BUILD_DIR/

# Install dependencies in the build directory
echo "Installing Lambda-compatible dependencies..."
cd $BUILD_DIR

# Create a virtual environment for clean dependency installation
python3 -m venv venv
source venv/bin/activate

# Install dependencies from requirements-minimal.txt
pip install -r ../requirements-minimal.txt -t .

# Remove unnecessary files to reduce package size
echo "Cleaning up package..."
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
find . -type d -name "*.dist-info" -exec rm -rf {} + 2>/dev/null || true
find . -type d -name "tests" -exec rm -rf {} + 2>/dev/null || true
find . -type f -name "*.pyc" -delete 2>/dev/null || true
find . -type f -name "*.pyo" -delete 2>/dev/null || true

# Deactivate virtual environment
deactivate

# Go back to root directory
cd ..

# Create the deployment package
echo "Creating deployment package..."
rm -f lambda_deployment_fixed_v2.zip
cd $BUILD_DIR
zip -r ../lambda_deployment_fixed_v2.zip . -x "venv/*" "*.pyc" "__pycache__/*"
cd ..

# Clean up build directory
rm -rf $BUILD_DIR

echo "Lambda deployment package created: lambda_deployment_fixed_v2.zip"
echo "Package size: $(du -h lambda_deployment_fixed_v2.zip | cut -f1)"
