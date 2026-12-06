+++
title = "GetExpectedGroupElectionResult"
api_version = "101051"
category = "Group & Instance"
+++

# GetExpectedGroupElectionResult

Determines the expected failure reason for a group election based on the election type and target unit tag.

## Signature

```lua
GetExpectedGroupElectionResult([GroupElectionType|#GroupElectionType] electionType, string targetUnitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| electionType | [GroupElectionType|#GroupElectionType] | The type of group election to check. |
| targetUnitTag | string | The unit tag of the target player. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| failureReason | [GroupElectionFailure|#GroupElectionFailure] | The expected failure reason for the election. |

## Example

```lua
local expectedResult = GetExpectedGroupElectionResult(GROUP_ELECTION_TYPE_GENERIC_UNANIMOUS)
if expectedResult ~= GROUP_ELECTION_FAILURE_NOT_GROUPED and expectedResult ~= GROUP_ELECTION_FAILURE_IN_BATTLEGROUND then
    -- Logic to proceed
end
