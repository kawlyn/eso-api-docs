+++
title = "Set3DRenderSpaceUsesDepthBuffer"
api_version = "101051"
category = "General"
+++

# Set3DRenderSpaceUsesDepthBuffer

Enables or disables depth buffering for the 3D render space.

## Signature

```lua
Set3DRenderSpaceUsesDepthBuffer(*bool* _usesDepthBuffer_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| usesDepthBuffer | bool | Determines whether the 3D render space uses depth buffering. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = CreateControl("", parent, CT_TEXTURE)
control:Create3DRenderSpace()
control:Set3DLocalDimensions(1, 1)
control:Set3DRenderSpaceUsesDepthBuffer(true)
