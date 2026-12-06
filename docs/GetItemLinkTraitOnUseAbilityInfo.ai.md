+++
title = "GetItemLinkTraitOnUseAbilityInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkTraitOnUseAbilityInfo

Retrieves information about on-use abilities associated with a specific trait on an item link.

## Signature

```lua
GetItemLinkTraitOnUseAbilityInfo(string itemLink, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |
| index | luaindex | The trait index to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAbility | bool | True if the trait has an associated on-use ability. |
| abilityDescription | string | The description of the on-use ability. |
| cooldown | integer | The cooldown duration of the ability. |
| hasScaling | bool | True if the ability scales with level. |
| minLevel | integer | The minimum level required to use the ability. |
| maxLevel | integer | The maximum level required to use the ability. |
| isChampionPoints | bool | True if the ability is a Champion Point ability. |

## Example

```lua
local hasAbility, description, cooldown, hasScaling, minLevel, maxLevel, isChampionPoints = GetItemLinkTraitOnUseAbilityInfo(itemLink, 1)
