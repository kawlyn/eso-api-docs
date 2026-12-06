+++
title = "SetTextureSampleProcessingWeight"
api_version = "101051"
category = "General"
+++

# SetTextureSampleProcessingWeight

Sets the processing weight for a specific texture sample type on a texture control.

## Signature

```lua
SetTextureSampleProcessingWeight(*[TextureSampleProcessing|#TextureSampleProcessing]* _sampleProcessingType_, *number* _weight_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sampleProcessingType | [TextureSampleProcessing|#TextureSampleProcessing] | A texture sample processing type, such as `TEX_SAMPLE_PROCESSING_RGB` or `TEX_SAMPLE_PROCESSING_ALPHA_AS_RGB`. |
| weight | number | The weight value to apply to the specified processing type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local texture = control:GetNamedChild("Texture")
texture:SetTextureSampleProcessingWeight(TEX_SAMPLE_PROCESSING_RGB, 1.0)
