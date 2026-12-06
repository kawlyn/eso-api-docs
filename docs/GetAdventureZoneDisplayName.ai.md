+++
title = "GetAdventureZoneDisplayName"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneDisplayName

Returns the localized display name of the current adventure zone.

## Signature

```lua
GetAdventureZoneDisplayName()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneName | string | The localized display name of the current adventure zone. |

## Example

```lua
local function GetAZDisplayName()
    return zo_strformat(SI_ADVENTURE_ZONE_TITLE_FORMATTER, GetAdventureZoneDisplayName())
end
