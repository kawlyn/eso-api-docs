+++
title = "GetSCTEventVisualInfoTextFontSizes"
api_version = "101051"
category = "General"
+++

# GetSCTEventVisualInfoTextFontSizes

Returns the font sizes for a specific event visual info ID and text type.

## Signature

```lua
GetSCTEventVisualInfoTextFontSizes(*integer* _SCTEventVisualInfoId_, *[SCTEventTextType|#SCTEventTextType]* _textType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| SCTEventVisualInfoId | integer | The ID of the event visual info. |
| textType | [SCTEventTextType|#SCTEventTextType] | The type of event text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyboardFontSize | integer | The font size for keyboard. |
| gamepadFontSize | integer | The font size for gamepad. |
| enabled | bool | Whether the font sizes are enabled. |

## Example

No examples found in call sites.
