+++
title = "GetCompanionRace"
api_version = "101051"
category = "General"
+++

# GetCompanionRace

Returns the race definition ID for the specified companion.

## Signature

```lua
GetCompanionRace(integer companionId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| companionId | integer | The definition ID of the companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| aRaceDefId | integer | The race definition ID of the companion. |

## Example

```lua
local companionId = GetActiveCompanionDefId()
local companionRaceId = GetCompanionRace(companionId)
