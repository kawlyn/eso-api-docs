+++
title = "IsCraftedAbilityDisabled"
api_version = "101051"
category = "General"
+++

# IsCraftedAbilityDisabled

Checks whether a crafted ability is disabled based on the provided ability ID.

## Signature

```lua
IsCraftedAbilityDisabled(craftedAbilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDisabled | bool | `true` if the ability is disabled, otherwise `false`. |

## Example

```lua
local isDisabled = IsCraftedAbilityDisabled(12345)
if isDisabled then
    print("Ability is disabled")
end
