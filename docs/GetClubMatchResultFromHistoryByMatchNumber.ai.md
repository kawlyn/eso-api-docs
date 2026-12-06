+++
title = "GetClubMatchResultFromHistoryByMatchNumber"
api_version = "101051"
category = "General"
+++

# GetClubMatchResultFromHistoryByMatchNumber

Retrieves match result details from club history based on a match index.

## Signature

```lua
GetClubMatchResultFromHistoryByMatchNumber(*integer* _matchIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| matchIndex | integer | The index of the match in the history list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRecord | bool | True if a record exists for the match index, otherwise false. |
| wasAWin | bool | True if the match was a win, otherwise false. |

## Example

No examples found in call sites.
