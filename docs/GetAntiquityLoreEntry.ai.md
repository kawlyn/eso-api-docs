+++
title = "GetAntiquityLoreEntry"
api_version = "101051"
category = "General"
+++

# GetAntiquityLoreEntry

Retrieves the display name and description for a specific lore entry of an antiquity.

## Signature

```lua
GetAntiquityLoreEntry(integer antiquityId, luaindex loreEntryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |
| loreEntryIndex | luaindex | The index of the lore entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the lore entry. |
| description | string | The description of the lore entry. |

## Example

```lua
local antiquityId = 12345
local loreEntryIndex = 1
local displayName, description = GetAntiquityLoreEntry(antiquityId, loreEntryIndex)
