+++
title = "GetAbilityInfoByIndex"
api_version = "101051"
category = "General"
+++

# GetAbilityInfoByIndex

Retrieves information about an ability by its index, including its name, icon, rank, and type.

## Signature

```lua
GetAbilityInfoByIndex(luaindex abilityIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityIndex | luaindex | The index of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the ability. |
| texture | string | The texture file path for the ability icon. |
| rank | integer | The rank of the ability. |
| actionSlotType | integer | The type of action slot. |
| passive | bool | Whether the ability is passive. |
| showInSpellbook | bool | Whether the ability shows in the spellbook. |

## Example

```lua
local name, textureFile, _, _, _, _ = GetAbilityInfoByIndex(learnedIndex)
