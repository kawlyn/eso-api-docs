+++
title = "SetDisabledTexture"
api_version = "101051"
category = "General"
+++

# SetDisabledTexture

Sets the disabled texture for a control.

## Signature

```lua
SetDisabledTexture(string textureFilename)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textureFilename | string | The filename of the texture to use when the control is disabled. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
button:SetDisabledTexture("MyDisabledTexture.dds")
