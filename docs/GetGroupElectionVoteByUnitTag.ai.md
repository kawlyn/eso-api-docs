+++
title = "GetGroupElectionVoteByUnitTag"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupElectionVoteByUnitTag

Retrieves the vote choice for a specific unit in a group election.

## Signature

```lua
GetGroupElectionVoteByUnitTag(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the player or unit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| choice | GroupVoteChoice | The vote choice for the specified unit. |

## Example

```lua
local vote = GetGroupElectionVoteByUnitTag(self.unitTag)
if vote ~= GROUP_VOTE_CHOICE_FOR and not UnitFrames.activeElection then
    vote = GROUP_VOTE_CHOICE_AGAINST
end
