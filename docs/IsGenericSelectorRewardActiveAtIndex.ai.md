+++
title = "IsGenericSelectorRewardActiveAtIndex"
api_version = "101051"
category = "General"
+++

# IsGenericSelectorRewardActiveAtIndex

Checks whether the reward at the specified index is currently active.

## Signature

```lua
IsGenericSelectorRewardActiveAtIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the reward to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isRewardActive | bool | `true` if the reward is active, `false` otherwise. |

## Example

```lua
for i = 1, 5 do
    if IsGenericSelectorRewardActiveAtIndex(i) then
        print("Reward is active")
    end
end
