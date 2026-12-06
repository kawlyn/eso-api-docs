+++
title = "GetVeterancyRankTitle"
api_version = "101051"
category = "General"
+++

# GetVeterancyRankTitle

Returns the title string for a specific veterancy rank based on the provided rank index and optional season ID.

## Signature

```lua
GetVeterancyRankTitle(luaindex rank, integer:nilable seasonId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The rank index. |
| seasonId | integer:nilable | The season ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rankTitle | string | The title string for the rank. |

## Example

```lua
local rankTitle = GetVeterancyRankTitle(1)
