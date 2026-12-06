+++
title = "GetSCTEventVisualInfoTextFormat"
api_version = "101051"
category = "General"
+++

# GetSCTEventVisualInfoTextFormat

Retrieves the text format string and enabled status for a specific SCT event visual info ID and text type.

## Signature

```lua
GetSCTEventVisualInfoTextFormat(*integer* _SCTEventVisualInfoId_, *[SCTEventTextType|#SCTEventTextType]* _textType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| SCTEventVisualInfoId | integer | The ID of the SCT event visual info. |
| textType | [SCTEventTextType|#SCTEventTextType] | The type of text to retrieve the format for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| format | string | The text format string. |
| enabled | bool | Whether the format is enabled. |

## Example

No examples found in call sites.
