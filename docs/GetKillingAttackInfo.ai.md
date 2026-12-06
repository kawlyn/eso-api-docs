+++
title = "GetKillingAttackInfo"
api_version = "101051"
category = "General"
+++

# GetKillingAttackInfo

Retrieves information about a specific killing attack from the death recap.

## Signature

```lua
GetKillingAttackInfo(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the killing attack to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| attackName | string | The name of the attack. |
| attackDamage | integer | The damage dealt by the attack. |
| attackIcon | textureName | The icon associated with the attack. |
| wasKillingBlow | bool | A boolean indicating if the attack was a killing blow. |
| castTimeAgoMS | integer | The time in milliseconds since the attack was cast. |
| durationMS | integer | The duration of the attack in milliseconds. |
| numAttackHits | integer | The number of hits the attack landed. |
| abilityId | integer | The ID of the ability used. |
| abilityFxIcon | textureName:nilable | The visual effect icon of the ability. |

## Example

```lua
for i = 1, GetNumKillingAttacks() do
    local attackName, attackDamage, attackIcon, wasKillingBlow, castTimeAgoMS, durationMS, numAttackHits, _, abilityFxIcon = GetKillingAttackInfo(i)
end
