+++
title = "CanJumpToGroupMember"
api_version = "101051"
category = "Group & Instance"
+++

# CanJumpToGroupMember

Checks if a player can jump to a specific group member.

## Signature

```lua
CanJumpToGroupMember(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the group member to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canJump | bool | True if the player can jump to the target, false otherwise. |
| result | [JumpToPlayerResult|#JumpToPlayerResult] | The specific result code of the jump attempt. |

## Example

```lua
local canJump, result = CanJumpToGroupMember("group1")
if canJump then
    -- Proceed with jump logic
end
