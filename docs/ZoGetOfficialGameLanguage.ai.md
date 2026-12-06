+++
title = "ZoGetOfficialGameLanguage"
api_version = "101051"
category = "General"
+++

# ZoGetOfficialGameLanguage

Returns the current official language of the game client.

## Signature

```lua
ZoGetOfficialGameLanguage()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| language | OfficialLanguage | The current official language of the game client. |

## Example

```lua
local officialLanguage = ZoGetOfficialGameLanguage()
local overrideFont = LANGUAGE_TO_FONT_OVERRIDE[officialLanguage]
if overrideFont then
    labelControl:SetFont(overrideFont)
    labelControl.shadowLabel:SetFont(overrideFont)
end
