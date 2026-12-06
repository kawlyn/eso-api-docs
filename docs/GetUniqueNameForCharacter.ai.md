+++
title = "GetUniqueNameForCharacter"
api_version = "101051"
category = "General"
+++

# GetUniqueNameForCharacter

Returns the unique name associated with the specified character name.

## Signature

```lua
GetUniqueNameForCharacter(string characterName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterName | string | The name of the character. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| uniqueName | string | The unique name for the character. |

## Example

```lua
local characterName = "PlayerName"
local uniqueName = GetUniqueNameForCharacter(characterName)
