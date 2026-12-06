+++
title = "SetTexture"
api_version = "101051"
category = "General"
+++

# SetTexture

Sets the texture file to use for the control.

## Signature

```lua
SetTexture(*string* _filename_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| filename | string | Sets the texture file to use. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local textureFileName = "MyTexture.dds"
control:SetTexture(textureFileName)
