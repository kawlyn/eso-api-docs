+++
title = "Set3DRenderSpaceToCurrentCamera"
api_version = "101051"
category = "General"
+++

# Set3DRenderSpaceToCurrentCamera

Sets the 3D render space of a control to match the current camera's render space.

## Signature

```lua
Set3DRenderSpaceToCurrentCamera(string controlName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| controlName | string | The name of the control to set the render space for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
Set3DRenderSpaceToCurrentCamera(self.control:GetName())
