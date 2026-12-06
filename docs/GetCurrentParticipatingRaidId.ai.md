+++
title = "GetCurrentParticipatingRaidId"
api_version = "101051"
category = "General"
+++

# GetCurrentParticipatingRaidId

Returns the ID of the raid the player is currently participating in.

## Signature

```lua
GetCurrentParticipatingRaidId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| | | |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentRaidId | integer | The ID of the raid the player is currently participating in. |

## Example

```lua
local currentRaidId = GetCurrentParticipatingRaidId()
if currentRaidId > 0 then
    print("Current raid ID: " .. currentRaidId)
end
