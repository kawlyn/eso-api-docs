+++
title = "SetTextureFromGuiTexture"
api_version = "101051"
category = "General"
+++

# SetTextureFromGuiTexture

Applies a GUI texture object to the texture slot of the control it is called on.

## Signature

```lua
SetTextureFromGuiTexture(*object* _guiTexture_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guiTexture | object | The GUI texture object to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local image = data:GetImage(imageIndex)
local imageControl = self:AcquireCustomControl(self:GetStyle("modBrowserListingImage"))
imageControl:GetNamedChild("Image"):SetTextureFromGuiTexture(image)
