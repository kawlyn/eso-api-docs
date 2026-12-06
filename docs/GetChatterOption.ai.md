+++
title = "GetChatterOption"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetChatterOption

Retrieves information about a specific chatter option based on its index.

## Signature

```lua
GetChatterOption(luaindex optionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| optionIndex | luaindex | The index of the chatter option to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| optionString | string | The string representation of the option. |
| optionType | integer | The type of the option. |
| optionalArgument | integer | An optional argument associated with the option. |
| isImportant | bool | Whether the option is important. |
| chosenBefore | bool | Whether the option has been chosen before. |
| teleportNPC | integer | The ID of the teleport NPC. |
| dialogueTone | [DialogueToneType|#DialogueToneType] | The tone of the dialogue. |

## Example

```lua
local optionString, optionType, optionalArg, isImportant, chosenBefore, teleportNPCId, dialogueTone = GetChatterOption(1)
