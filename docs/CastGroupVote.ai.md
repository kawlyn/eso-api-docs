+++
title = "CastGroupVote"
api_version = "101051"
category = "Group & Instance"
+++

# CastGroupVote

Initiates a group vote for the current group election.

## Signature

```lua
CastGroupVote(vote)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| vote | GroupVoteChoice | The choice to cast for the current group election. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CastGroupVote(GROUP_VOTE_CHOICE_FOR)
CastGroupVote(GROUP_VOTE_CHOICE_AGAINST)
