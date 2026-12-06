+++
title = "DoesGroupModificationRequireVote"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupModificationRequireVote

Determines whether voting is required to modify the group.

## Signature

```lua
DoesGroupModificationRequireVote()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| doesRequireVote | bool | True if voting is required to modify the group, false otherwise. |

## Example

```lua
local requiresVote = DoesGroupModificationRequireVote()
if not requiresVote then
    -- Leader can disband group immediately
end
