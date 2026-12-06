+++
title = "GetSCTEventVisualInfoTextColor"
api_version = "101051"
category = "General"
+++

# GetSCTEventVisualInfoTextColor

Returns the red, green, blue color values and enabled status for a specific event visual info text type.

## Signature

```lua
GetSCTEventVisualInfoTextColor(*integer* _SCTEventVisualInfoId_, *[SCTEventTextType|#SCTEventTextType]* _textType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| SCTEventVisualInfoId | integer | The ID of the event visual info. |
| textType | [SCTEventTextType|#SCTEventTextType] | The type of text to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| r | number | The red color component. |
| g | number | The green color component. |
| b | number | The blue color component. |
| enabled | bool | Whether the text is enabled. |

## Example

No examples found in call sites.
