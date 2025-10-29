from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from typing import List, Optional
import logging
from contextlib import asynccontextmanager

from models import (
    Asset, AssetCreate, AssetUpdate, 
    AssetResponse, AssetListResponse
)
from asset_service import asset_service

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    logger.info("Starting Financial Assets API...")
    yield
    logger.info("Shutting down Financial Assets API...")

# Initialize FastAPI app
app = FastAPI(
    title="Financial Assets API",
    description="A REST API for managing financial assets with Firebase backend",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/", response_model=dict)
async def root():
    """Health check endpoint"""
    return {
        "message": "Financial Assets API is running",
        "version": "1.0.0",
        "status": "healthy"
    }

@app.post("/assets", response_model=AssetResponse, status_code=status.HTTP_201_CREATED)
async def create_asset(asset_data: AssetCreate):
    """Create a new financial asset"""
    try:
        new_asset = asset_service.create_asset(asset_data)
        return AssetResponse(
            success=True,
            message="Asset created successfully",
            data=new_asset
        )
    except Exception as e:
        logger.error(f"Error creating asset: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create asset: {str(e)}"
        )

@app.get("/assets", response_model=AssetListResponse)
async def get_all_assets():
    """Retrieve all financial assets"""
    try:
        assets = asset_service.get_all_assets()
        return AssetListResponse(
            success=True,
            message="Assets retrieved successfully",
            data=assets,
            total=len(assets)
        )
    except Exception as e:
        logger.error(f"Error retrieving assets: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve assets: {str(e)}"
        )

@app.get("/assets/{asset_id}", response_model=AssetResponse)
async def get_asset(asset_id: str):
    """Retrieve a specific asset by ID"""
    try:
        asset = asset_service.get_asset(asset_id)
        if not asset:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Asset with ID {asset_id} not found"
            )
        
        return AssetResponse(
            success=True,
            message="Asset retrieved successfully",
            data=asset
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving asset {asset_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve asset: {str(e)}"
        )

@app.put("/assets/{asset_id}", response_model=AssetResponse)
async def update_asset(asset_id: str, update_data: AssetUpdate):
    """Update an existing asset"""
    try:
        updated_asset = asset_service.update_asset(asset_id, update_data)
        if not updated_asset:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Asset with ID {asset_id} not found"
            )
        
        return AssetResponse(
            success=True,
            message="Asset updated successfully",
            data=updated_asset
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating asset {asset_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update asset: {str(e)}"
        )

@app.delete("/assets/{asset_id}", response_model=AssetResponse)
async def delete_asset(asset_id: str):
    """Delete an asset"""
    try:
        deleted = asset_service.delete_asset(asset_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Asset with ID {asset_id} not found"
            )
        
        return AssetResponse(
            success=True,
            message="Asset deleted successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting asset {asset_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete asset: {str(e)}"
        )

@app.get("/assets/type/{asset_type}", response_model=AssetListResponse)
async def get_assets_by_type(asset_type: str):
    """Retrieve assets filtered by type"""
    try:
        assets = asset_service.get_assets_by_type(asset_type)
        return AssetListResponse(
            success=True,
            message=f"Assets of type {asset_type} retrieved successfully",
            data=assets,
            total=len(assets)
        )
    except Exception as e:
        logger.error(f"Error retrieving assets by type {asset_type}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve assets by type: {str(e)}"
        )

@app.get("/assets/summary/total-value", response_model=dict)
async def get_total_portfolio_value():
    """Get the total value of all assets"""
    try:
        total_value = asset_service.get_total_value()
        return {
            "success": True,
            "message": "Total portfolio value calculated successfully",
            "total_value": total_value,
            "currency": "USD"
        }
    except Exception as e:
        logger.error(f"Error calculating total portfolio value: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to calculate total value: {str(e)}"
        )

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler for unhandled errors"""
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "message": "An unexpected error occurred",
            "detail": "Please try again later"
        }
    )

if __name__ == "__main__":
    import uvicorn
    import os
    
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )