+++
title = "GetItemLinkOnUseAbilityInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkOnUseAbilityInfo

Returns information about the on-use ability associated with the specified item link.

## Signature

```lua
GetItemLinkOnUseAbilityInfo(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to query for on-use ability information. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAbility | bool | Indicates if the item has an on-use ability. |
| abilityHeader | string | The header text for the ability. |
| abilityDescription | string | The description of the ability. |
| cooldown | integer | The cooldown duration of the ability. |
| hasScaling | bool | Indicates if the ability scales with player level. |
| minLevel | integer | The minimum level required to use the ability. |
| maxLevel | integer | The maximum level for the ability. |
| isChampionPoints | bool | Indicates if the ability is a Champion Point ability. |
| remainingCooldown | integer | The remaining cooldown time of the ability. |

## Example

```lua
local hasAbility, abilityHeader, abilityDescription, cooldown, hasScaling, minLevel, maxLevel, isChampionPoints, remainingCooldown = GetItemLinkOnUseAbilityInfo(itemLink)
if hasAbility then
    if abilityHeader ~= "" then
        print(abilityHeader)
    end
    print(abilityDescription)
end
