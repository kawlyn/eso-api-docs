+++
title = "IsAbilityUltimate"
api_version = "101051"
category = "General"
+++

# IsAbilityUltimate

Checks if the specified ability ID is an ultimate ability.

## Signature

```lua
IsAbilityUltimate(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUltimate | bool | True if the ability is an ultimate, false otherwise. |

## Example

```lua
local isUltimate = IsAbilityUltimate(12345)
