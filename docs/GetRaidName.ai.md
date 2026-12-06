+++
title = "GetRaidName"
api_version = "101051"
category = "General"
+++

# GetRaidName

Returns the name of a raid based on the provided raid ID.

## Signature

```lua
GetRaidName(*integer* _raidId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidId | integer | The ID of the raid. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the raid. |

## Example

```lua
local raidName = GetRaidName(raidId)
