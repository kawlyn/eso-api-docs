+++
title = "SetTextureReleaseOption"
api_version = "101051"
category = "General"
+++

# SetTextureReleaseOption

Sets the texture release option for a texture control to determine when the texture is released from memory.

## Signature

```lua
SetTextureReleaseOption([ReleaseReferenceOptions|#ReleaseReferenceOptions] releaseOption)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| releaseOption | [ReleaseReferenceOptions|#ReleaseReferenceOptions] | Determines when the texture is released from memory. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local textureControl = self:CreateTextureControl(ZO_CROWN_CRATES_CARD_TEXTURE_LEVEL_REWARD)
textureControl:SetTextureReleaseOption(RELEASE_TEXTURE_AT_ZERO_REFERENCES)
