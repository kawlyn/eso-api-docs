+++
title = "IsAdventureZoneActive"
api_version = "101051"
category = "General"
+++

# IsAdventureZoneActive

Checks if the current zone is an active adventure zone.

## Signature

```lua
IsAdventureZoneActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAdventureZoneActive | bool | True if the current zone is an active adventure zone, otherwise False. |

## Example

```lua
local hidden = not (IsInAdventureZone() and IsAdventureZoneActive())
