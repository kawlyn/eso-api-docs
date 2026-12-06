+++
title = "CanCombinationFragmentBeUnlocked"
api_version = "101051"
category = "General"
+++

# CanCombinationFragmentBeUnlocked

Checks whether a combination fragment collectible can be unlocked.

## Signature

```lua
CanCombinationFragmentBeUnlocked(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeUnlocked | bool | True if the fragment can be unlocked, false otherwise. |

## Example

```lua
local grantedCollectibleId = 12345
if CanCombinationFragmentBeUnlocked(grantedCollectibleId) then
    print("The fragment can be unlocked.")
else
    print("The fragment cannot be unlocked.")
end
