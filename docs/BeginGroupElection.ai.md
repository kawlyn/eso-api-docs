+++
title = "BeginGroupElection"
api_version = "101051"
category = "Group & Instance"
+++

# BeginGroupElection

Starts a group election with the specified type, descriptor, target, and flags.

## Signature

```lua
function BeginGroupElection(electionType, electionDescriptor, targetUnitTag, flags)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| electionType | [GroupElectionType|#GroupElectionType] | The type of group election to start. |
| electionDescriptor | string | A descriptor string for the election context. |
| targetUnitTag | string | The unit tag of the target member, or nil if none. |
| flags | [GroupElectionFlags|#GroupElectionFlags] | Election behavior flags. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sentSuccessfully | bool | True if the election request was sent successfully. |

## Example

```lua
-- Start a ready check election requiring all votes and ignoring offline members
local flags = GROUP_ELECTION_FLAGS_REQUIRE_ALL_VOTES + GROUP_ELECTION_FLAGS_IGNORE_OFFLINE_MEMBERS
local success = BeginGroupElection(GROUP_ELECTION_TYPE_GENERIC_UNANIMOUS, ZO_GROUP_ELECTION_DESCRIPTORS.READY_CHECK, nil, flags)
