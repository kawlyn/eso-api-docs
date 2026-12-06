+++
title = "IsGroupFinderSearchOnCooldown"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupFinderSearchOnCooldown

Checks whether the group finder search feature is currently on cooldown.

## Signature

```lua
IsGroupFinderSearchOnCooldown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSearchOnCooldown | bool | True if the group finder search is on cooldown, otherwise false. |

## Example

```lua
if not IsGroupFinderSearchOnCooldown() then
    print("Search is available")
end
