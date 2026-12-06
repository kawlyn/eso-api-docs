+++
title = "DoesKillingAttackHaveAttacker"
api_version = "101051"
category = "General"
+++

# DoesKillingAttackHaveAttacker

Checks whether a killing attack has an attacker associated with the specified index.

## Signature

```lua
DoesKillingAttackHaveAttacker(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the killing attack. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAttacker | bool | True if the attack has an attacker, false otherwise. |

## Example

```lua
if DoesKillingAttackHaveAttacker(attackInfo.index) then
    -- Retrieve attacker details
end
