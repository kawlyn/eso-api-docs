+++
title = "GetBattlegroundDescription"
api_version = "101051"
category = "General"
+++

# GetBattlegroundDescription

Returns the description string for a specific battleground ID.

## Signature

```lua
GetBattlegroundDescription(*integer* _battlegroundId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | Identifies the battleground. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string of the battleground. |

## Example

```lua
local description = GetBattlegroundDescription(1)
