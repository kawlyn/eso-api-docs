+++
title = "GetFriendCharacterInfo"
api_version = "101051"
category = "General"
+++

# GetFriendCharacterInfo

Retrieves character information for a friend at the specified index.

## Signature

```lua
GetFriendCharacterInfo(luaindex friendIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| friendIndex | luaindex | The index of the friend in the friends list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasCharacter | bool | True if the friend has a character on the current server. |
| characterName | string | The name of the friend's character. |
| zoneName | string | The name of the zone where the friend's character is located. |
| classType | integer | The class type of the friend's character. |
| alliance | [Alliance|#Alliance] | The alliance of the friend's character. |
| level | integer | The level of the friend's character. |
| championRank | integer | The champion rank of the friend's character. |
| zoneId | integer | The ID of the zone where the friend's character is located. |
| consoleId | id64 | The unique ID of the friend's character. |

## Example

```lua
local hasCharacter, characterName, zone, class, alliance, level, championPoints, zoneId, consoleId = GetFriendCharacterInfo(friendIndex)
if hasCharacter then
    print(characterName)
end
