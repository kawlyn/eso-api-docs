+++
title = "GetGroupFinderStatusReason"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderStatusReason

Returns a status reason indicating why the group finder creation or editing might be restricted.

## Signature

```lua
GetGroupFinderStatusReason()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| statusReason | GroupFinderActionResult | Returns a status reason indicating why the group finder creation or editing might be restricted. |

## Example

```lua
local statusResult = GetGroupFinderStatusReason()
if statusResult == GROUP_FINDER_ACTION_RESULT_FAILED_ACCOUNT_TYPE_BLOCKS_CREATION then
    -- Handle restricted account type
end
