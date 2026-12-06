+++
title = "IsCurrentlySearchingForGroup"
api_version = "101051"
category = "Group & Instance"
+++

# IsCurrentlySearchingForGroup

Checks whether the player is currently searching for a group.

## Signature

```lua
IsCurrentlySearchingForGroup()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSearching | bool | True if the player is searching for a group, otherwise false. |

## Example

```lua
if IsCurrentlySearchingForGroup() then
    d("You are currently searching for a group.")
else
    d("You are not searching for a group.")
end
