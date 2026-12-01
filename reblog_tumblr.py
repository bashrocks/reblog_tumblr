# -*- coding: utf-8 -*-
#
# No Rights Reserved
# http://creativecommons.org/publicdomain/zero/1.0/

"""Reblog Tumblr helper.
Code largely cloned from aka863/reblog_tumblr.py
https://gist.github.com/aka863/b332b54ecf6cdb3b9af3d5bc9e123245

which was inspired heavily by rudyryk/merge_tumblr_blogs.py
https://gist.github.com/rudyryk/84bab07d6d76be4f7a5e


Reblog all posts from one of your Tumblrs to another. Handy for consolidating.
Note: Tumblr will put limits on how many times you can reblog/post.
In my experience, it is about 250/day.
Usage:
1. Install dependencies: pip install pytumblr
2. Set auth parameters: consumer_key, consumer_secret, oauth_token, oauth_secret
3. Set source and destination blogs: from_blog, to_blog
4. Run: python reblog_tumblr.py
"""
import json
import pytumblr

# Setup keys here: https://api.tumblr.com/console
consumer_key = '***'
consumer_secret = '***'
oauth_token = '***'
oauth_secret = '***'

# Source and destination blogs
from_blog = '***' # Read posts from
to_blog = '***' # Send reblogs to

def get_posts():
    offset = 0
    while (offset < total_posts):
        posts = client.posts(from_blog, limit=20, offset=offset)
        send_posts(posts, offset, total_posts)
        offset += 20
    return

def send_posts(posts, offset, total_posts):
    count = offset
    for p in posts['posts']:
        count += 1
        print("Reblogging post %s of %s..." % (count, total_posts))
        client.reblog(to_blog, id=p['id'], reblog_key=p['reblog_key'])

if __name__ == '__main__':
    client = pytumblr.TumblrRestClient(consumer_key, consumer_secret, oauth_token, oauth_secret)
    from_posts = client.posts(from_blog)
    to_posts = client.posts(to_blog)
    total_posts = from_posts['total_posts']
    get_posts()
    print("Sent %s posts from %s to %s." % (total_posts, from_blog, to_blog))
