+++
title = "GetGroupFinderSearchListingLeaderCharacterNameByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingLeaderCharacterNameByIndex

Returns the character name of the leader for a specific group finder search listing index.

## Signature

```lua
GetGroupFinderSearchListingLeaderCharacterNameByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| characterName | string | The character name of the leader. |

## Example

```lua
local index = 1
local leaderName = GetGroupFinderSearchListingLeaderCharacterNameByIndex(index)
