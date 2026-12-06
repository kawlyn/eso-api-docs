+++
title = "GetGroupElectionInfo"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupElectionInfo

Retrieves information about the current group election, including the election type, time remaining, descriptor, and target unit.

## Signature

```lua
GetGroupElectionInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| electionType | GroupElectionType | The type of the group election. |
| timeRemainingSeconds | integer | The remaining time in seconds for the election. |
| electionDescriptor | string | The descriptor string for the election. |
| targetUnitTag | string:nilable | The unit tag of the target player, or nil if not applicable. |

## Example

```lua
local electionType, timeRemainingSeconds, descriptor, targetUnitTag = GetGroupElectionInfo()
