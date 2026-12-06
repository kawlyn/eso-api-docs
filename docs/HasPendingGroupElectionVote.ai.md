+++
title = "HasPendingGroupElectionVote"
api_version = "101051"
category = "Group & Instance"
+++

# HasPendingGroupElectionVote

Checks if the player has a pending vote to cast in a group election.

## Signature

```lua
HasPendingGroupElectionVote()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPendingVote | bool | Checks if the player has a pending vote to cast in a group election. |

## Example

```lua
if HasPendingGroupElectionVote() then
    OnGroupElectionNotificationAdded()
end
