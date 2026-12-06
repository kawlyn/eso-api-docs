+++
title = "GetPlayerLocationName"
api_version = "101051"
category = "General"
+++

# GetPlayerLocationName

Returns the name of the player's current location.

## Signature

```lua
GetPlayerLocationName()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mapName | string | The name of the player's current location. |

## Example

```lua
local zoneName = GetPlayerLocationName()
if(zoneName == "") then
    zoneName = GetString(SI_GAMEPAD_PLAYER_PROGERSS_BAR_UNKNOWN_ZONE)
else
    zoneName = zo_strformat(SI_WINDOW_TITLE_WORLD_MAP, zoneName)
end
